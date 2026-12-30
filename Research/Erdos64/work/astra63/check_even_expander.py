"""Exhaustive small rooted variation and scale controls for even_expander.md."""
from itertools import combinations

import networkx as nx


def rooted():
    cases = square = triangles = 0
    for g in nx.graph_atlas_g() + [nx.petersen_graph(), nx.heawood_graph()]:
        if len(g) < 3 or not nx.is_biconnected(g):
            continue
        freqs = {len(c) for c in nx.simple_cycles(g, length_bound=4)}
        low = {v for v in g if g.degree(v) == 2}
        for s, t in combinations(g, 2):
            if not low <= {s, t}:
                continue
            opts = {len(p)-1 for p in nx.all_simple_paths(g, s, t)}
            assert any(x+1 in opts or x+2 in opts for x in opts)
            square += 4 in freqs
            triangles += 3 in freqs
            cases += 1
    print("admissible terminal pairs", cases, "with triangles", triangles,
          "with squares", square)


def sizes():
    count = 0
    for i in range(24, 51):
        t = 1 << i
        q = t**13
        n = t**1000
        for p in (t**27, t**28):
            assert 1000*q*q <= p
            assert 6*p <= t**29
            assert 3*p*q + 10*p <= t**43
            assert 6*p*t**50 <= t**80
            assert (t**5+1)*(t**5+2)+2*t**3 <= q
            assert (t**400+t**83*t**400) <= t**484
            assert (t**980+t**83*t**850) <= t**981
            assert 6*p*2*t**82 < (t**150-6*p+1)*t**50
            assert 128*(n-1).bit_length()+1 <= t
            count += 1
    print("endpoint scale checks", count)


if __name__ == "__main__":
    rooted()
    sizes()
