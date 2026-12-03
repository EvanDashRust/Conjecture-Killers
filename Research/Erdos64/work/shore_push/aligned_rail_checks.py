"""Literal cycle tests for the arbitrary-partner rail results."""

import argparse
import json
from collections import Counter
from pathlib import Path


def matchings(sites):
    if not sites:
        yield ()
        return
    first = sites[0]
    for j, other in enumerate(sites[1:], 1):
        for tail in matchings(sites[1:j] + sites[j + 1:]):
            yield ((first, other),) + tail


def dyadic(columns):
    graph = [set() for _ in range(6 * len(columns))]
    def edge(x, y):
        graph[x].add(y)
        graph[y].add(x)
    for k, pairs in enumerate(columns):
        for x, y in pairs:
            edge(6*k+x, 6*k+y)
        if k:
            for x in range(6):
                edge(6*k+x-6, 6*k+x)
    for size in (4, 8, 16):
        if size > len(graph):
            break
        for root in range(len(graph)):
            def visit(u, used):
                if len(used) == size:
                    return root in graph[u]
                return any(visit(v, used | {v}) for v in graph[u] - used if v > root)
            if visit(root, {root}):
                return size
    return 0


def width_six():
    choices = list(matchings(list(range(6))))
    assert len(choices) == 15
    current = [(choices[0],)]
    record = []
    for _ in range(3):
        survivors = []
        counts = Counter()
        for prefix in current:
            for column in choices:
                word = prefix + (column,)
                result = dyadic(word)
                counts[result] += 1
                if result == 0:
                    survivors.append(word)
        current = survivors
        record.append(dict(sorted(counts.items())))
    assert not current
    return record


def construct():
    # Force the first repeated sampled partner to occur at positions 8 and 64.
    m, base = 3, 8
    partner = [1 + t % m for t in range(base**m + 1)]
    partner[64] = partner[8]
    partner[65] = 2
    assert all(a != b for a,b in zip(partner,partner[1:]))
    last = {}
    for s in range(m+1):
        j = base**s
        name = partner[j]
        if name in last:
            i = last[name]
            break
        last[name] = j
    detours = {}
    for left in range(i+1, j-2*m+1, 2*m):
        if len(detours) == i-1:
            break
        seen = {}
        for t in range(left, left+2*m):
            c = partner[t]
            if c == name:
                continue
            if c in seen:
                detours[seen[c]] = (t,c)
                break
            seen[c] = t
    assert len(detours) == i-1 > 0
    cycle = []
    t = i
    while t <= j:
        cycle.append((0,t))
        if t in detours:
            u,c = detours[t]
            cycle.extend((c,v) for v in range(t,u+1))
            cycle.append((0,u))
            t = u
        t += 1
    cycle.extend((name,v) for v in range(j,i-1,-1))
    assert len(set(cycle)) == len(cycle) == 2*j
    for (a,x),(b,y) in zip(cycle,cycle[1:]+cycle[:1]):
        assert (a == b and abs(x-y) == 1) or (x == y and {a,b} == {0,partner[x]})
    return dict(end_columns=[i,j], base=base, partner_count=m,
                detours=sorted((k,*v) for k,v in detours.items()), cycle=cycle)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', type=Path)
    args = parser.parse_args()
    result = dict(six_rail_pruning=width_six(), aligned_witness=construct())
    encoded = json.dumps(result, indent=2)
    if args.check:
        assert json.loads(encoded) == json.loads(args.check.read_text())
        print('Width-six census and physical detour witness agree.')
    else:
        print(encoded)


if __name__ == '__main__':
    main()
