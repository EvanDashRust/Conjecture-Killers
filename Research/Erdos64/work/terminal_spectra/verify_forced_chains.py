"""Check the two serial modules, the all-optimum bounds, and explicit five scales."""
from collections import Counter
from pathlib import Path
import json
from verify_rooted_cubic import minimum_defects
from verify_all_optima_root import cycles, dyadic, edge

HERE = Path(__file__).resolve().parent


def paths(edges, a, b, colors=None):
    adj = {}
    for u,v in edges:
        adj.setdefault(u,[]).append(v)
        adj.setdefault(v,[]).append(u)
    menus = {}
    def visit(v, walk, used, cost):
        if v==b:
            menus.setdefault((len(walk)-1,cost),list(walk))
            return
        for w in adj[v]:
            if w not in used:
                visit(w,walk+[w],used|{w},cost+int(colors is not None and colors[w]==colors[v]))
    visit(a,[a],{a},0)
    return menus


def scales(budget):
    pairs = [(1,5),(2,3),(4,7),(8,9),(10,11)]
    exterior = 12
    rows = []
    for a,b in pairs:
        parity = int((a-b)%2==0)
        # 40s+6t = 2^(even) requires s=1 mod 3. The parity of s makes
        # the two ends of the chain compatible with the core coloring.
        s = exterior+budget+2
        while s%3!=1 or s%2!=parity:
            s += 1
        D = 4
        while D<320*s:
            D *= 4
        t = (D-40*s)//6
        assert 40*s+6*t==D and t>=2 and s>exterior+budget+1
        assert 2*(4*t+1)>D and D+1+exterior<2*D
        rows.append(dict(ports=[a,b],D=D,B_modules=s,A_modules=t,exterior_bound=exterior))
        exterior += D+1
    return rows


def main():
    base = json.loads((HERE.parent/"physical_dichotomy"/"completion_results.json").read_text())[-1]["result"]
    restored = {edge(a,b) for a,b in base["T"]+base["M"]}
    bports = (20,23)
    assert bports in restored and minimum_defects(sorted(restored))[0]==10
    B = restored-{bports}
    bc = base["color"]
    assert sum(bc[u]==bc[v] for u,v in B)==9 and bc[20]==bc[23]
    bm = paths(B,*bports,bc)
    assert (39,1) in bm
    assert not any(dyadic(len(c)) for c in cycles({e for e in B if bc[e[0]]!=bc[e[1]]}))
    A = {edge(i,(i+1)%6) for i in range(6)}|{(0,2),(3,5)}
    ac = [i%2 for i in range(6)]
    am = paths(A,1,4,ac)
    assert set(am)=={(3,0),(4,1),(5,2)}
    assert minimum_defects(sorted(A))[0]==2 and Counter(map(len,cycles({e for e in A if ac[e[0]]!=ac[e[1]]})))=={6:1}
    best = None
    for mask in range(32):
        cc = [(mask>>v)&1 for v in range(6)]
        if sum(cc[u]==cc[v] for u,v in A)==2 and (5,0) in paths(A,1,4,cc):
            best=cc
    assert best is not None and best[1]!=best[4]
    chain_scales = scales(2)
    # A concrete 2-connected ring on 1024 vertices with one B per 36 As.
    # Store each physical edge, both optimal cuts, and a common Hamilton witness.
    colors=[[],[]]
    edges,witness,join_data=[],[],[]
    for idx in range(4):
        for typ in ["B"]+["A"]*36:
            gs,ends,cs,way = ((B,bports,[bc,bc],bm[39,1]) if typ=="B" else
                (A,(1,4),[ac,best],paths(A,1,4,best)[5,0]))
            lo = len(colors[0])
            edges.extend((lo+u,lo+v) for u,v in gs)
            join_data.append([lo+ends[0],lo+ends[1]])
            witness.extend(lo+v for v in way)
            for i,c in enumerate(cs):
                flip = 0 if len(join_data)==1 else 1^colors[i][join_data[-2][1]]^c[ends[0]]
                colors[i].extend(flip^v for v in c)
    joins = [edge(join_data[i-1][1],pair[0]) for i,pair in enumerate(join_data)]
    edges = set(edge(*e) for e in edges)|set(joins)
    assert len(edges)==1536 and len(witness)==len(set(witness))==1024
    for c,cost in zip(colors,[292,4]):
        assert sum(c[u]==c[v] for u,v in edges)==324 and all(c[u]!=c[v] for u,v in joins)
        ring_edges = [edge(u,v) for u,v in zip(witness,witness[1:]+witness[:1])]
        assert set(ring_edges)<=edges and sum(c[u]==c[v] for u,v in ring_edges)==cost
    data=dict(budget=2,scales=chain_scales,one_mate_B_hamiltonian=bm[39,1],A_routes=list(am.values()),
              ring=dict(edges=sorted(edges),colors=colors,root=joins[0],hamilton=witness))
    (HERE/"forced_chains.json").write_text(json.dumps(data,separators=(",",":"))+"\n")
    print("A menus (length,mates)",sorted(am),"B distance",min(p for p,m in bm),"one-mate Hamilton path checked")
    print("literal 1024-vertex ring, 1536 edges, both optimum costs 324; rooted C1024 costs 292 and 4")
    print("five-scale forced-mate construction, guaranteed budget exceeded",data["budget"])
    for row in chain_scales:
        print(row)


if __name__=="__main__":
    main()
