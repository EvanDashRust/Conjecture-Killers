"""Cross-check finite root criterion by exhaustive label assignments."""
from itertools import combinations, product
from collections import defaultdict

assert __debug__


def power(q):
    return q >= 4 and (q & (q-1)) == 0


def conflicts(offers):
    return [(a, b) for a, b in combinations(range(len(offers)), 2)
            if offers[a][0] != offers[b][0]
            and power(offers[a][1] + offers[b][1])]


def root_rule(offers):
    # Build the forest by descending prices, without testing all sums.
    prices = defaultdict(list)
    adj = [set() for _ in offers]
    for i, (rec, v) in enumerate(offers):
        prices[v].append(i)
    for i, (rec, v) in enumerate(offers):
        if v & (v-1):
            parent = (1 << v.bit_length()) - v
            for j in prices.get(parent, []):
                if offers[j][0] != rec:
                    adj[i].add(j)
                    adj[j].add(i)
    for v, group in prices.items():
        if v == 1 or v & (v-1) or len(group) == 1:
            continue
        if len(group) > 2:
            return True
        reached = set()
        stack = [group[0]]
        while stack:
            u = stack.pop()
            if u not in reached:
                reached.add(u)
                stack.extend(adj[u] - reached)
        if group[1] in reached:
            return True
    return False


def brute(offers):
    edges = conflicts(offers)
    # Fix the first bit by symmetry. Explicitly try every remaining bit.
    return all(any((mask >> a & 1) == (mask >> b & 1) for a, b in edges)
               for mask in range(0, 1 << len(offers), 2))


def strings(n):
    vals = [4]
    for _ in range(n):
        vals.append((1 << (vals[-1].bit_length() + 1)) - vals[-1])
    return [(i, v) for i in (0, 1) for v in vals[:-1]] + [(2, vals[-1])]


def physical_five():
    # Realize literal arm choices and count simple physical cycles by DFS.
    offers = strings(2)
    assert offers == [(0, 4), (0, 12), (1, 4), (1, 12), (2, 20)]
    for bits in product((3, 4), repeat=5):
        G = [set() for _ in range(5)]

        def link(u, v):
            assert u != v and v not in G[u]
            G[u].add(v)
            G[v].add(u)

        link(0, 1)
        link(1, 2)
        for (i, v), label in zip(offers, bits):
            u = i
            for _ in range(v - abs(i - 1) - 1):
                j = len(G)
                G.append(set())
                link(u, j)
                u = j
            link(u, label)
        lengths = set()
        for x in range(len(G)):
            stack = [(x, {x})]
            while stack:
                y, seen = stack.pop()
                if x in G[y] and len(seen) >= 3:
                    lengths.add(len(seen))
                for w in G[y] - seen:
                    if w > x:
                        stack.append((w, seen | {w}))
        pay = {offers[i][1] + offers[j][1] for i, j in conflicts(offers)
               if bits[i] == bits[j]}
        assert pay and pay <= lengths and pay <= {8, 16, 32}
    print("five-occurrence physical assignments", 32)


if __name__ == "__main__":
    cases = forced = 0
    for palette in ((1, 2, 3, 6), (4, 12, 20, 28), (2, 4, 6, 10)):
        for menus in product(range(1, 16), repeat=3):
            offers = [(i, v) for i, mask in enumerate(menus)
                      for j, v in enumerate(palette) if mask >> j & 1]
            r = root_rule(offers)
            assert r == brute(offers)
            cases += 1
            forced += r
    print("menu systems", cases, "forced", forced)
    for n in range(1, 26):
        offers = strings(n)
        edges = conflicts(offers)
        assert root_rule(offers) and len(edges) == len(offers) == 2*n+1
        assert all(sum(i in e for e in edges) == 2 for i in range(len(offers)))
        for i in range(len(offers)):
            assert not root_rule(offers[:i] + offers[i+1:])
    print("minimal odd obstructions checked from 3 to 51")
    physical_five()
    print("PASS finite incidence tests only")
