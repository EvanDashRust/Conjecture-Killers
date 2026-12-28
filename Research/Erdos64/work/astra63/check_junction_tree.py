"""Exact-mate spacings, active trees and small clocks. Python standard library."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random

from check_tagged_transfer import link, chain, all_paths

rng = Random(88014)


def odd_divisor(a):
    return bool(a and a & (a-1))


def exact_spacings():
    count = Counter()
    for k in range(480):
        L = rng.randint(5, 16)
        a = rng.randint(0, L)
        step = 3 if k % 2 else 1
        h, p = L*step, a*step
        # Use actual subdivisions on the main circle and on at most two inserted
        # nested parallel parts meeting the entry a in their open interiors.
        G = {x: {} for x in range(2*h)}
        for x in G:
            link(G, x, (x+1) % (2*h))
        left, right = 0, L
        subcuts = set()
        for _ in range(1 + (k % 2)):
            if not left < a < right or right-left < 4:
                break
            u, v = rng.randint(left, a-1), rng.randint(a+1, right)
            if v-u < 3 or (u, v) == (left, right):
                break
            left, right = u, v
            chain(G, u*step, v*step, (v-u)*step)
            subcuts.update([u*step, v*step])
        if k % 3 == 0:
            chain(G, 0, h, h)
        serial = set(range(2*h))
        if subcuts:
            serial -= set(range(min(subcuts)+1, max(subcuts)))
        if k % 3 == 0:
            serial &= {0, h}
        candidates = [x for x in serial if x != p and ((x+h) % (2*h)) in serial]
        diffs = {}
        for x in candidates:
            prices = sorted(set(all_paths(G, p, x)))
            diffs[x] = gcd(*(v-prices[0] for v in prices))

        def legal(U):
            return all(odd_divisor(gcd(diffs[x], diffs[y])) or diffs[x] == diffs[y] == 0
                       for x in U for y in U)

        mandatory = {0, h} - {p}
        if not legal(mandatory):
            continue
        count["admitted_centers"] += 1
        count["with_nested_boundaries"] += bool(subcuts)
        # Every tested pair comes with both its antipodes unless one is p.
        # It suffices to check pairs for a bound on every neighboring distance.
        subset = sorted(candidates)
        if len(subset) > 12:
            subset = sorted(rng.sample(subset, 12))
        for x in subset:
            for y in subset:
                U = (mandatory | {x, y, (x+h) % (2*h), (y+h) % (2*h)}) - {p}
                if legal(U):
                    cuts = sorted(U | subcuts | {p})
                    assert all(b-a >= 3 for a,b in zip(cuts, cuts[1:]+[cuts[0]+2*h]))
                    count["admitted_pairs"] += 1
                else:
                    count["excluded_pairs"] += 1
    print("Nested exact access", dict(sorted(count.items())))


def turn_clock(n, edges, lengths):
    # Each base edge e gives directed copies 2e and 2e+1. Track times explicitly.
    oriented, steps = [], []
    for (i,j), length in zip(edges, lengths):
        oriented.extend(((i,j), (j,i)))
        steps.extend([length]*2)
    starts = [set() for _ in range(n)]
    states, path = [], []
    for arc, (i,j) in enumerate(oriented):
        path.append(list(range(len(states), len(states)+steps[arc])))
        starts[i].add(len(states))
        states.extend([arc]*steps[arc])
    pred = [0]*len(states)
    for arc, seq in enumerate(path):
        for x,y in zip(seq,seq[1:]):
            pred[y] |= 1 << x
        for nxt in starts[oriented[arc][1]]:
            if states[nxt] != (arc^1):
                pred[nxt] |= 1 << seq[-1]
    departures = [sum(1 << st for st in S) for S in starts]
    count = 0
    for arc,(x, _) in enumerate(oriented):
        mask = 1 << path[arc][0]
        first = {}
        while mask not in first:
            first[mask] = len(first)
            prev = mask
            mask = 0
            while prev:
                mask |= pred[(prev & -prev).bit_length()-1]
                prev &= prev - 1
        period = len(first)-first[mask]
        for chosen,(u,v) in enumerate(oriented):
            if x != u:
                continue
            N = steps[chosen]
            assert (2*N) % period == 0
            for Y, j in first.items():
                if j < first[mask]:
                    continue
                if j % period == 0:
                    assert Y & departures[u] == departures[u]
                if (j-N) % period == 0:
                    assert Y & departures[v] == departures[v]
            count += 1
    return count


def clock_checks():
    c = 0
    for _ in range(95):
        n = rng.choice([2, 3, 4, 5])
        edges = list(combinations(range(n),2))
        if n < 4:
            edges *= 3
        c += turn_clock(n, edges, [rng.randint(1,8) for _ in edges])
    print("Directed target / independent incident length clocks", c)


def local_T(typ, shifts):
    # Tree comparison at a common real y. Each abstract arm is a full pole
    # plus 0,1 or 2 joins. Distance 1 tree links identify on the second side.
    # The skeleton stores the arm label to test all through menus at once.
    n = 2 if typ == 1 else 4
    tree = [(0, 1, 2)]
    arms = [(0, shifts[0]), (1, shifts[1])]
    if typ == 1:
        arms.extend([(0, 1+shifts[2]), (1, 1+shifts[3])])
    else:
        tree.extend([(0, 2, 1), (1, 3, 1)])
        arms.extend([(2, 1+shifts[2]), (2, 1+shifts[3]), (3, 1+shifts[4]), (3, 1+shifts[5])])
    assert all(0 <= s <= 2 for pos,s in arms)
    G = {x: {} for x in range(n)}
    for i,j,l in tree:
        link(G, i, j, l)
    desired = []
    for i, (x,a) in enumerate(arms):
        for j,(y,b) in enumerate(arms[:i]):
            dist = next(all_paths(G, x, y))
            desired.append(((j,i), a+b+dist))
    right = list(range(n,2*n))
    for i,j,l in tree:
        if l == 1:
            right[j] = right[i]
    adj = {}
    degree = Counter()
    def edge(x, y, cost, index=None):
        key = len(adj)
        adj[key] = x,y,cost,index
        degree.update((x,y))
    for i,j,l in tree:
        edge(i,j,1)
        if l == 2:
            edge(right[i], right[j], 1)
    for i,(x,a) in enumerate(arms):
        edge(x, right[x], a, i)
    assert min(degree.values()) >= 3
    # Enumerate edge subsets giving a connected simple cycle, permitting
    # parallel pole edges in the contracted comparison.
    got = []
    for mask in range(1,1 << len(adj)):
        d, tags, links, charge = Counter(), [], [], 0
        for k,(x,y,w,index) in adj.items():
            if mask >> k & 1:
                d.update((x,y))
                links.append((x,y))
                charge += w
                if index is not None:
                    tags.append(index)
        if set(d.values()) != {2}:
            continue
        access = {links[0][0]}
        for _ in range(len(d)):
            for x,y in links:
                if x in access or y in access:
                    access.update([x,y])
        if len(access) == len(d):
            assert len(tags) == 2
            got.append((tuple(tags), charge))
    assert sorted(got) == sorted(desired)
    return len(got)


def trees():
    counts = Counter()
    for typ in (1, 2):
        for shifts in product(range(3), range(3), *(range(2) for _ in range(2*typ))):
            counts["comparisons"] += 1
            counts["crossings"] += local_T(typ, shifts)
    print("Two-copy singleton prices", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    exact_spacings()
    clock_checks()
    trees()
