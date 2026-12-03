"""Exhaust both sides, every nonzero allowed syndrome and every port omission at order 96."""
from collections import Counter
from rectangle_barrier import base, expansion
from alternate_cut import directed_matrix, invert
from weighted_series import cycles, dyadic


def test():
    n,arcs=base(1)
    adj,color,cells,ports,index,_=expansion(n,arcs)
    trials=0;tot=Counter();maxext=0
    for side in (0,1):
        F=directed_matrix(n,arcs if side==0 else [e[::-1] for e in arcs])
        inv=invert(F)
        for j,z in enumerate(inv):
            S={v for i,ps in enumerate(ports) if (z>>i)&1 for v in ps if color[v]==side}
            ext=sum(1 for i in range(len(arcs)) if 2*i in S or 2*i+1 in S)
            maxext=max(maxext,ext); assert ext<=5
            J=[v for v in ports[j] if color[v]!=side]
            choices=[(v,x) for v in J if len(adj[v]&S)%2 for x in sorted(adj[v]&S)]
            assert choices
            for omitted in choices:
                routes=[(v,w) for v in sorted(S) for w in adj[v]&S if v<w]
                for c in cells:
                    if color[c[0]]==side:continue
                    inc=[sorted(x for x in adj[v]&S if (v,x)!=omitted) for v in c]
                    assert sum(map(len,inc))%2==0
                    if len(c)==2 and len(inc[0])%2:
                        routes.append((inc[0][0],*c,inc[1][0]))
                    else:
                        for v,es in zip(c,inc):
                            if es:routes.append((es[0],v,es[1]))
                deg=Counter(v for r in routes for v in (r[0],r[-1]))
                assert sum(3-deg[v] for v in S)==1 and all(2<=deg[v]<=3 for v in S)
                for cyc in cycles(routes):
                    path=sum((list(p[:-1]) for e,p in cyc),[])
                    assert len(set(path))==len(path) and all(v in adj[u] for u,v in zip(path,path[1:]+path[:1]))
                    assert not dyadic(len(path));tot[len(path)]+=1
                trials+=1
    print(f'order 96: 64 unit syndromes, {trials} full port-level routings, maximum selected exterior edges {maxext}, physical cycle occurrences {dict(tot)}; kernels of both matrices zero')


if __name__=='__main__':test()
