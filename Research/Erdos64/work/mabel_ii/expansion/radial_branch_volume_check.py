"""Tests for through-sibling extensions and bounded-cost descriptions."""
from collections import Counter
from itertools import permutations
from math import ceil, log, log2, sqrt
from random import Random

import networkx as nx


def cuts():
    counts = Counter()
    for g in nx.graph_atlas_g():
        if len(g) < 4 or min(dict(g.degree()).values()) < 3:
            continue
        if nx.node_connectivity(g) < 3:
            continue
        # All bonds of size three by bipartitions, including singletons.
        vs = list(g)
        for bits in range(1, 1 << (len(g)-1)):
            left = {x for j,x in enumerate(vs) if bits >> j & 1}
            right = set(g) - left
            bonds = [(a,b) for a in left for b in g[a] if b in right]
            if len(bonds) != 3:
                continue
            for mark, active, other in permutations(bonds):
                if any(g.degree(x) != 3 for x in mark):
                    continue
                for i in [0, 1]:
                    first, second = (left,right) if not i else (right,left)
                    x, y = mark[i], mark[1-i]
                    a, b = active[i], active[1-i]
                    u, v = other[i], other[1-i]
                    if len(first) == 1:
                        assert x == u == a
                        prefix = [x]
                    else:
                        assert len({x,u,a}) == 3
                        prefix = nx.shortest_path(g.subgraph(first-{a}),x,u)
                    suffix = nx.shortest_path(g.subgraph(second),v,b)
                    route = prefix + suffix
                    assert nx.is_simple_path(g, route)
                    steps = set(map(frozenset,zip(route,route[1:])))
                    assert not steps & {frozenset(mark),frozenset(active)}
                    assert frozenset(other) in steps
                    assert a not in route or a == x
                    # Test a lead or an identification at each child end.
                    for lose1 in range(1 + int(a != x)):
                        for lose2 in range(1 + int(b != y)):
                            first_child = a if lose1 else -1
                            second_child = b if lose2 else -2
                            path = route if lose2 else route + [second_child]
                            assert len(set(path)) == len(path)
                            assert set(path) & {first_child,second_child} == {second_child}
                            counts["identified" if lose1 or lose2 else "two leads"] += 1
                    counts["shared port" if x == a or y == b else "proper cut"] += 1
    assert all(counts[k] for k in ("shared port", "proper cut", "identified"))
    for k in sorted(counts):
        print(k, counts[k])

def coding():
    rng = Random(9263765)
    visits = paid = light = max_depth = 0
    for _ in range(150):
        p = rng.randint(8,500)
        children = {}
        prices = {():p}
        stack = [()]
        while stack:
            v = stack.pop()
            h = prices[v]
            if h < 3 or len(prices) > 300 or rng.random() < .06:
                children[v] = []
                continue
            arity = rng.randint(1,5)
            values = [rng.randrange(1,h)]
            for k in range(arity-1):
                top = h//2 if k else h-1
                values.append(rng.randint(1,top))
            rng.shuffle(values)
            children[v] = [v+(idx,) for idx in range(arity)]
            for idx, child in enumerate(children[v]):
                prices[child] = values[idx]
                stack.append(child)
        seen = set()
        for v in prices:
            visits += 1
            max_depth = max(max_depth,len(v))
            budget = bits = 0
            instructions = {}
            binary = []
            for i, j in enumerate(v):
                node = v[:i]
                heavy = [w for w in children[node] if 2*prices[w] > prices[node]]
                out = v[:i+1]
                if out not in heavy:
                    instructions[i] = j
                    k = p / (2**(len(instructions)-1))
                    assert prices[node] <= k
                    bits += sqrt(k*log(2*k))
                    light += 1
                elif len(heavy) == 2:
                    side = heavy.index(out)
                    binary.append(side)
                    budget += prices[heavy[1-side]]
                    paid += 1
            assert len(instructions) <= ceil(log2(p))
            assert len(binary)*(len(binary)+1) <= 4*budget
            assert bits <= 4*sqrt(p*log(2*p))
            code = len(v),tuple(instructions.items()),tuple(binary)
            assert code not in seen
            seen.add(code)
            decoded = ()
            stream = iter(binary)
            for i in range(len(v)):
                if i in instructions:
                    decoded = children[decoded][instructions[i]]
                else:
                    heavy = [w for w in children[decoded] if 2*prices[w] > prices[decoded]]
                    decoded = heavy[next(stream) if len(heavy) == 2 else 0]
            assert decoded == v and list(stream) == []
    print("nodes, charged choices, small choices, depth", visits, paid, light, max_depth)


if __name__ == "__main__":
    cuts()
    coding()
