"""Independent small checks for the all-prime-exponent obstruction over G78."""
from pathlib import Path
from itertools import combinations
import json
from pole_covers import graph6,LIB,wiring,bits
from quotient_network import path_list
from verify_h15_certificate import verify_states,coedge
from rung_paths import findcycle


def main():
    D=Path(__file__).parent;g=graph6(LIB['A7']);V=set(range(7));adj=[set(bits(x)) for x in g]
    _,ch=wiring(g);stats=verify_states(json.loads((D/'a7_checked_combinations.json').read_text()),adj,ch)
    central={(0,5),(0,6),(3,4)};tip={(3,5),(4,6)}
    edges={(x,y) for x,s in enumerate(adj) for y in s if x<y}
    data={};ports=[0,1,2]
    for x,y in edges:
        h=g.copy();h[x]^=1<<y;h[y]^=1<<x
        s={len(p) for p in path_list(h,V,x,y)}
        assert s==({5,6,7} if (x,y) in central else {3,5,6} if (x,y) in tip else {3,6,7})
        data[x,y]={ab:{len(p) for p in path_list(h,V,*ab)} for ab in combinations(ports,2)}
    C={min(tuple(coedge(e,adj,ch)),tuple(-x for x in coedge(e,adj,ch))) for e in central};assert len(C)==1
    assert all(any({5,6,7}<=data[e][pair] for e in central) for pair in combinations(ports,2))
    for t in (3,5,7,9):
        S={0}
        for _ in range(t):S={i+j for i in S for j in (3,6,7)}
        assert any(z>2 and z&(z-1)==0 for z in S)==(t!=9)
    # Literally enumerate balanced path families in an integer coedge lift.
    # A common partial vertex potential makes all different sheet copies
    # disjoint, for any finite target group after specialization.
    for e in edges:
        for b in (1,2):
            ps=path_list(g,V,0,b);fams={}
            for mask in range(1,1<<len(ps)):
                use={};lens=set();ok=True
                for j,path in enumerate(ps):
                    if not mask>>j&1:continue
                    z=0
                    for i,v in enumerate(path):
                        if i:
                            u=path[i-1];z+=int((u,v)==e)-int((v,u)==e)
                        if v in use and use[v]!=z:ok=False;break
                        use[v]=z
                    if not ok:break
                    lens.add(len(path))
                if ok:fams.setdefault(use[b],[]).append(lens)
            def can(A):return {v for v,F in fams.items() if any(set(A)<=B for B in F)}
            if e in central:assert any(abs(i-j)==1 for i in can([3,4]) for j in can([5,6,7]))
            elif e in tip:
                assert (can([3,5,6]) and can([6,7])) or can([3,4,6,7])
            else:
                assert (can([3,6,7]) and can([4,5,6])) or (can([3,4,5,6]) and can([6,7]))
    network=json.loads((D/'G78_network.json').read_text());q=network['quotient']
    H=[sum(1<<v for v in ns if v) if u else 0 for u,ns in enumerate(q)]
    # Also exhibit a literal all-H7 cycle whose full interval doubles.
    G=graph6((D/'exoo_g78_correct.g6').read_text().strip())
    for l in (5,6):assert findcycle(H,l)
    part=list(map(set,network['parts']))
    def search(p):
        if len(p)>=3 and H[p[-1]]>>p[0]&1:
            lo=hi=0
            for i,u in enumerate(p):
                A=part[u]
                def port(v):return next(x for x in A if any(G[x]>>z&1 for z in part[v]))
                S={len(a) for a in path_list(G,A,port(p[i-1]),port(p[(i+1)%len(p)]))}
                assert len(S)==max(S)-min(S)+1;lo+=min(S);hi+=max(S)
            if 2*lo<=hi:return p,lo,hi
        for v in bits(H[p[-1]]):
            if v<=p[0] or v in p:continue
            r=search([*p,v])
            if r:return r
    rich=next(r for u in range(1,10) if (r:=search([u])))
    print('H7A rigidity',dict(stats),'all coedge spectra checked')
    print('H7A-only cycles',findcycle(H,5),findcycle(H,6),'full-interval cycle',rich)


if __name__=='__main__':
    assert __debug__
    main()
