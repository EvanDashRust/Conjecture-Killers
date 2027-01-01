"""Physical lock geometry on small atlas graphs, without dyadic hypotheses."""
from collections import Counter
from pathlib import Path
import re
import networkx as nx
C = Counter()
here = Path(__file__).resolve().parent


def lock(G, P, low):
    b = len(P)-1
    a = max(len(p)-1 for p in low)
    g = b-a
    r = next(i for i in range(1,a+1) if all(p[:i+1] != P[:i+1] for p in low))
    Y = P[:r]
    W = nx.restricted_view(G, Y, [])
    y = P[-1]
    X = set(nx.node_connected_component(W, y))
    d = nx.single_source_shortest_path_length(W,y)
    rows = [(i,u,i+1+d[u]) for i,v in enumerate(Y) for u in G[v] if u in X]
    near = [(j,v) for j,v,t in rows if t<=a]
    far = [(i,u) for i,u,t in rows if t>=b]
    assert len(near)+len(far) == len(rows)
    assert any(j == r-1 for j,v in near)
    assert (r-1,P[r]) in far
    for i,u in far:
        s = nx.single_source_shortest_path_length(W, u)
        for j,v in near:
            assert s[v] >= g+j-i >= g-r+1
            C["opposite incidence pairs"] += 1
            C["full gap not always available"] += s[v] < g
            C["sharp boundary distances"] += s[v] == g-r+1
            C["shared foot at a long lock"] += u == v
    C["locks tested"] += 1
    C["short lock"] += r < g


for G in nx.graph_atlas_g():
    if len(G) < 4 or len(G)>7 or G.size() > len(G)+2 or not nx.is_biconnected(G):
        continue
    for x in G:
        for y in G:
            if x == y:
                continue
            Ps = list(nx.all_simple_paths(G,x,y))
            for P in Ps:
                low = [p for p in Ps if len(p)<len(P)]
                if low and max(len(p) for p in low) + 1 < len(P):
                    lock(G,P,low)
for target in re.findall(r"\]\(([^)]+)\)", (here/"radial_uniform_lock.md").read_text(encoding="utf8")):
    if "://" in target:
        continue
    name, _, anchor = target.partition("#")
    p = here/name
    assert p.is_file(), target
    if anchor:
        hs = (line.lstrip("# ").lower() for line in p.read_text(encoding="utf8").splitlines()
              if line.startswith("#"))
        assert anchor in {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in hs}, target
    C["local references"] += 1
for key, n in sorted(C.items()):
    print(key, "=", n)
print("PASS finite physical threshold tests. No analytic bound checked.")
