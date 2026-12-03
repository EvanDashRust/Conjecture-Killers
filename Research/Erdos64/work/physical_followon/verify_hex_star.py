"""Expand the center, three distinct neighboring C6s, connectors and mates; DFS actual vertices."""
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
import json


def literal(center, marks, blueprint):
    adj = defaultdict(dict)
    colors = {}
    def edge(v,w,mono):
        assert v != w and w not in adj[v]
        adj[v][w] = adj[w][v] = mono
    def ring(j, phase):
        for k in range(6):
            colors[j,k] = phase ^ (k%2)
            edge((j,k),(j,(k+1)%6),0)
    ring(0,0)
    actual = []
    for j,(b,m,option) in enumerate(zip(center,marks,blueprint),1):
        ring(j, 1-colors[0,b])
        if option:
            # The neighbor's selected branch is 0, its matched site is option.
            # A geometric realization of each required port pair exists:
            # 0 is a branch and option a mark in one of these two triangles.
            assert any(option not in tri for tri in ((0,2,4),(0,1,3)))
            if colors[0,m] != colors[j,option]:
                return None
            edge((0,b),(j,0),0)
            edge((0,m),(j,option),1)
            actual.append(tuple(sorted(set((2+option,8-option)))))
        else:
            if (b-m)%6!=3 or blueprint.count(0)>1:
                return None
            colors[j,6] = 1-colors[0,b]
            colors[j,7] = colors[0,b]
            edge((0,b),(j,6),0)
            edge((j,6),(j,7),0)
            edge((j,7),(j,0),0)
            edge((0,m),(j,6),1)
            edge((j,3),(j,7),1)
            actual.append((2,))
    for v in adj:
        assert len(adj[v]) <= 3 and sum(adj[v].values()) <= 1
        assert all(int(colors[v]==colors[w]) == mono for w,mono in adj[v].items())
    return adj,tuple(actual)


def circuits(adj):
    found = set()
    for root in adj:
        def follow(path, mates):
            v = path[-1]
            for w,m in adj[v].items():
                if m+mates>2:
                    continue
                if w == root and len(path) in (4,8,16) and path[1] < v:
                    found.add((len(path),m+mates))
                elif len(path)<16 and w>root and w not in path:
                    follow((*path,w), m+mates)
        follow((root,),0)
    return found


def main():
    supplied = json.loads((Path(__file__).parent / "hex_star.json").read_text())
    want = {(tuple(b),tuple(m),tuple(map(tuple,v))) for b,m,ds,v,spectrum in supplied}
    survivors = set()
    patterns = Counter()
    for center in ((0,2,4),(0,1,3)):
        for mark in permutations(set(range(6))-set(center)):
            for blueprint in product(range(4),repeat=3):
                result = literal(center,mark,blueprint)
                if result is None:
                    continue
                adj,vals = result
                hits = circuits(adj)
                assert all(m == 2 for _,m in hits)
                patterns[tuple(sorted(length for length,m in hits))] += 1
                if not hits:
                    assert center==(0,1,3) and blueprint.count(3)>=2
                    survivors.add((center,mark,vals))
    assert sum(patterns.values()) == 35 and survivors == want
    print("Available two-mate dyadic lengths:",dict(sorted(patterns.items())))
    print("Five residual layouts exactly match hex_star.json.")


if __name__ == "__main__":
    main()
