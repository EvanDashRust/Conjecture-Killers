"""Literal subset-flip check of the ten positively certified twice-punctured patches."""
from collections import Counter
from pathlib import Path
import json

from verify_heawood_weights import cycle_space, graph_data
from verify_heawood_matching import make_patch


def check(kernel, row):
    n = 12
    color, crossing = make_patch(n,kernel,row["color"],row["heavy"])
    N = len(color)
    mates = [tuple(e) for e in row["realization"]["mates"]]
    occupied = [v for e in mates for v in e]
    assert len(set(occupied)) == len(occupied)
    assert all(a>=n and b>=n and a!=b and color[a]==color[b] for a,b in mates)
    edges = crossing+mates
    simple = cycle_space(N,edges)
    lengths = Counter(c.bit_count() for c in simple)
    assert min(lengths) >= 5 and all(k & (k-1) for k in lengths)
    stars = [sum(1<<i for i,e in enumerate(edges) if v in e) for v in range(N)]
    # Missing branch incidences must cross. Missing subdivision-site
    # incidences are monochromatic: that makes every such site degree two in T.
    coeff = [(3-s.bit_count()) * (1 if v>=n else -1) for v,s in enumerate(stars)]
    assert all(abs(a)<=3 for a in coeff)
    assert sum(-x for x in coeff if x<0)==6
    assert set(v for v in range(n,N) if coeff[v])==set(range(n,N))-set(occupied)
    original = (1<<len(crossing))-1
    after = original
    status = 0
    port_gain = 0
    gains = Counter({0:1})
    for i in range(1,1<<N):
        bit = i & -i
        v = bit.bit_length()-1
        after ^= stars[v]
        port_gain += -coeff[v] if status&bit else coeff[v]
        status ^= bit
        gains[after.bit_count()-len(crossing)+port_gain] += 1
    assert sum(gains.values()) == 1<<N
    assert max(gains) == 0
    return dict(color=row["color"],heavy=row["heavy"],mates=mates,
                orbit=row["multiplicity"], vertices=N, subsets=1<<N,
                max_gain=max(gains), tied_subsets=gains[0], circle_lengths=sorted(lengths))


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    kernel,_ = graph_data((0,1))
    rows = json.loads((here/"signed_ports.json").read_text())
    verified = [check(kernel,r) for r in rows if r["realization"]]
    assert len(verified) == 10
    for r in verified:
        print(r["color"],r["heavy"],r["vertices"],r["subsets"],r["max_gain"],r["tied_subsets"])
    print("representatives, labeled multiplicity, subsets:",
          len(verified),sum(r["orbit"] for r in verified),sum(r["subsets"] for r in verified))
    (here/"verify_signed_ports.json").write_text(json.dumps(verified,indent=1)+"\n")
