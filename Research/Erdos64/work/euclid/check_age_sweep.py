"""Compare the next-layer rule to brute simple paths, including hanging pieces."""
from itertools import combinations
from random import Random
from collections import Counter
import networkx as nx
import json
from age_sweep import sweep, load_graph, joint
from pathlib import Path

rng = Random(649347)
counts = Counter()


def verify(g, s, t):
    got, hist = sweep(g,s,t)
    paths = list(nx.all_simple_paths(g,s,t))
    def length(p):
        return sum(g[u][v].get('weight',1) for u,v in zip(p,p[1:]))
    exact = {i:min((length(p) for p in paths if i in p), default=None) for i in g}
    assert got == exact
    F = set()
    for item in hist:
        a = item['price']
        assert set(item['new']) == {i for i in g if exact[i] == a}
        if F:
            owners = list(nx.connected_components(g.subgraph(set(g)-F)))
            for u,v in combinations(sorted(F),2):
                # Use all physically disjoint approaches, independent of costs.
                def paths_to(x,y):
                    return [[x]] if x==y else nx.all_simple_paths(g.subgraph(F),x,y)
                if len(F) <= 6:
                    choices = [length(p)+length(q) for i,j in [(s,t),(t,s)]
                               for p in paths_to(u,i) for q in paths_to(v,j)
                               if set(p).isdisjoint(q)]
                    assert min(choices) == joint(g.subgraph(F),u,v,s,t)
                    counts["joint_costs"] += 1
            for z in owners:
                # All sibling interiors may be dropped without changing ages there.
                sub = [p for p in paths if set(p) <= F | z]
                for v in z:
                    assert min((length(p) for p in sub if v in p), default=None) == got[v]
                counts["owner_restrictions"] += 1
            for p in paths:
                if length(p) >= 2*a-hist[hist.index(item)-1]['price']:
                    continue
                assert sum(u in F and v not in F for u,v in zip(p,p[1:])) <= 1
                counts['window_paths'] += 1
        F.update(item['new'])
    counts["layers"] += len(hist)
    counts["graphs"] += 1
    counts["unreachable"] += sum(v is None for v in got.values())
    counts["ties"] += sum(len(r['witnesses'])>1 for r in hist)


verify(load_graph(json.loads(Path('age_example.json').read_text())),0,4)
for i in range(330):
    n = rng.randrange(4,10)
    g = nx.gnp_random_graph(n,rng.uniform(.17,.48),seed=rng)
    if not nx.has_path(g,0,1):
        continue
    if i%3:
        for e in g.edges:
            g.edges[e]['weight'] = rng.choice([1,2,3,5,13,10**10])
    verify(g,0,1)
print(dict(sorted(counts.items())))
