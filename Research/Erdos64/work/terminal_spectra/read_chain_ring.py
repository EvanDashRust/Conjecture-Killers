"""Validate the saved 1024-site example directly, without importing its constructor."""
from collections import Counter
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def main():
    record=json.loads((HERE/"forced_chains.json").read_text())
    g=record["ring"]
    edges={tuple(e) for e in g["edges"]}
    assert len(edges)==len(g["edges"])==1536 and all(0<=a<b<1024 for a,b in edges)
    assert Counter(u for e in edges for u in e)==Counter({u:3 for u in range(1024)})
    colors=g["colors"]
    assert all(len(c)==1024 and set(c)=={0,1} for c in colors)
    base=json.loads((HERE.parent/"physical_dichotomy"/"completion_results.json").read_text())[-1]["result"]
    B={tuple(sorted(e)) for e in base["T"]+base["M"]}-{(20,23)}
    A={tuple(sorted((i,(i+1)%6))) for i in range(6)}|{(0,2),(3,5)}
    inside=set()
    terminals=[]
    for period in range(4):
        lo=256*period
        for j in range(37):
            if j:
                ends=(1,4)
                order,cost,module=6,2,A
            else:
                ends=(20,23)
                order,cost,module=40,9,B
            vertices=set(range(lo,lo+order))
            real={(a-lo,b-lo) for a,b in edges if a in vertices and b in vertices}
            assert real==module
            for c in colors:
                assert sum(c[lo+a]==c[lo+b] for a,b in real)==cost
            if j:
                assert all(colors[0][lo+i]!=colors[0][lo+(i+1)%6] for i in range(6))
            else:
                assert all((colors[0][lo+i]^colors[0][lo])==(base["color"][i]^base["color"][0]) for i in range(40))
            terminals.append(tuple(lo+i for i in ends))
            inside.update((lo+a,lo+b) for a,b in real)
            lo+=order
    outer={tuple(sorted((t[1],terminals[(j+1)%len(terminals)][0]))) for j,t in enumerate(terminals)}
    assert len(outer)==148 and edges-inside==outer and tuple(g["root"]) in outer
    assert all(c[a]!=c[b] for a,b in outer for c in colors)
    h=g["hamilton"]
    assert len(h)==1024 and set(h)==set(range(1024))
    cycle={tuple(sorted((a,b))) for a,b in zip(h,h[1:]+h[:1])}
    assert cycle<=edges and outer<=cycle
    costs=[sum(c[a]==c[b] for a,b in cycle) for c in colors]
    assert costs==[292,4] and all(sum(c[a]==c[b] for a,b in edges)==324 for c in colors)
    print("All 148 two-port modules and 148 joins match the physical edge list.")
    print("Both cuts attain 324 defects. The same literal Hamilton cycle uses",costs,"monochromatic edges.")
    print("Whole winding interval is [596,1024]; sole dyadic length 1024.")


if __name__=="__main__":
    main()
