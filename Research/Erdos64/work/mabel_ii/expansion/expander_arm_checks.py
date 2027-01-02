"""Check signed packing, external incidence accounting, and linear scale bins."""

from collections import Counter
from itertools import combinations
from math import ceil, log
from random import Random

import networkx as nx


def scales():
    rng, out = Random(45219), Counter()
    for h in range(1, 25):
        for _ in range(30):
            mult = rng.randrange(3, 40)
            threshold = mult*h
            saves = [rng.randint(threshold, 5*threshold) for _ in range(h)]
            seen, total = {0:0}, 0
            for i, x in enumerate(saves):
                total += x
                rem = total % h
                if rem in seen:
                    w = sum(saves[seen[rem]:i+1])
                    break
                seen[rem] = i+1
            else:
                raise AssertionError("prefix collision required")
            assert w >= threshold and w % h == 0
            assert all(w-(w//h-t)*h == t*h for t in range(1, mult+1))
            out["positive-step batches"] += 1
    for _ in range(1000):
        n = rng.randint(12, 220)
        d = rng.randint(100, 5000)
        rank = rng.randint(2, 10)
        values = [rng.randrange(1, 10000) for _ in range(n)]
        classes, kept = {}, []
        for x in values:
            if x*rank < d:
                kept.append(x)
            else:
                k = (x*rank//d).bit_length()-1
                classes.setdefault(k, []).append(x)
        for group in classes.values():
            assert max(group) < 2*min(group)
            if len(group) >= rank:
                kept.extend(group)
        M = max(d, sum(values))
        L = 1+log(M/d)
        assert n-len(kept) <= 2*rank*(L+log(rank))
        if kept:
            assert max(kept)*rank <= max(d, 2*sum(kept))
        out["uneven price bins"] += 1
    for low in range(1, 90):
        for delta in range(1, 50):
            top = 2*low+delta
            scale = 1 << (ceil(2*low+delta/2)-1).bit_length()
            witnesses = [x for x in range(low, top+1) if low <= scale-x <= top]
            assert len(witnesses) >= delta/2
            out["reflected intervals"] += 1
    print("Arithmetic", dict(out))


def tiles():
    rng, out = Random(614796), Counter()
    for _ in range(250):
        n = rng.randrange(22, 70)
        T = rng.randrange(4, 12)
        path = list(range(n))
        G = nx.path_graph(path)
        parts = []
        free = n
        contacts = [{x} for x in path]
        for j in range(n//2):
            feet = set(rng.sample(path, rng.randint(1, 4)))
            if len(feet) == 2 and rng.randrange(5) == 0:
                a, b = sorted(feet)
                contacts[a].add(b)
                contacts[b].add(a)
                G.add_edge(a, b)
            else:
                size = rng.randint(1, 4)
                C = set(range(free, free+size))
                G.add_nodes_from(C)
                nx.add_path(G, sorted(C))
                for t in feet:
                    G.add_edge(t, rng.choice(sorted(C)))
                    contacts[t].update(feet)
                parts.append((C, feet))
                free += size
        r = rng.randint(1, T//2)
        misses = Counter()
        for shift in range(T+1):
            groups = [set(path[i:i+T+1]) for i in range(shift, n-T, T+1)]
            used = set()
            for I in groups:
                S = I.copy()
                for C, feet in parts:
                    if feet <= I:
                        S.update(C)
                assert not S & used
                used.update(S)
                for v in S-I:
                    assert set(G[v]) <= S
                for v in I:
                    if set(G[v]) - S:
                        assert contacts[v] - I or min(I) == v or max(I) == v
                        misses[v] += 1
                out["true tiles"] += 1
        for v in range(T+1, n-T-1):
            if all(abs(v-x) < r for x in contacts[v]):
                assert misses[v] <= 2*r+2
                out["shift charges"] += 1
    print("Contact accounting", dict(out))


def three():
    count = 0
    for a, b, c in combinations(range(13), 3):
        for i in range(1, 9):
            for j in range(1, 9):
                for k in range(1, 9):
                    assert (i+j, j+k, i+k) != (b-a, c-b, c-a)
                    count += 1
    print("Pendant triples", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scales()
    tiles()
    three()
