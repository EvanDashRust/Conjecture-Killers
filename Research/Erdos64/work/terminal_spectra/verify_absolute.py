"""Check a 30-vertex calibration and the finite inputs of physical chain isolation."""
from collections import Counter
from pathlib import Path
import json
from verify_all_optima_root import cycles, cycle_edges, dyadic, edge

HERE=Path(__file__).resolve().parent


def main():
    A={edge(i,(i+1)%6) for i in range(6)}|{(0,2),(3,5)}
    E=set()
    joins=set()
    for j in range(5):
        E.update((6*j+a,6*j+b) for a,b in A)
        joins.add(edge(6*j+4,6*((j+1)%5)+1))
    E |= joins
    assert len(E)==45 and Counter(v for e in E for v in e)==Counter({v:3 for v in range(30)})
    # Successive modules can all use the alternating C6 in this labeling.
    col=[v%2 for v in range(30)]
    assert sum(col[a]==col[b] for a,b in E)==10
    all_cycles=list(cycles(E))
    hits=[c for c in all_cycles if dyadic(len(c))]
    assert len(hits)==5 and {len(c) for c in hits}=={4}
    assert len(set().union(*(set(c) for c in hits)))==20
    assert all(sum(col[a]==col[b] for a,b in cycle_edges(c))==2 for c in hits)
    windings={len(c) for c in all_cycles if set(cycle_edges(c))&joins}
    assert windings==set(range(20,31))
    data=dict(edges=sorted(E),colors=col,joins=sorted(joins),dyadics=hits,
              winding_lengths=sorted(windings),cycle_histogram=dict(sorted(Counter(map(len,all_cycles)).items())))
    (HERE/"absolute_ring_30.json").write_text(json.dumps(data,separators=(",",":"))+"\n")
    print("30 vertices, 45 edges, optimal defect 10 by ten disjoint triangles.")
    print("All",len(all_cycles),"simple cycles checked. Exactly five dyadics, all disjoint C4s.")
    print("All five use two mates in the supplied optimum. Winding lengths 20 through 30.")


if __name__=="__main__":
    main()
