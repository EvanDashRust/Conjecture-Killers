"""Fix the quotient C6 and realize a physical C16 in a zero-syndrome, one-sided kernel.

One chosen head and an outside partner share their sole outgoing neighbor.
This is a direct test on exactly the same 96-vertex graph as the sparse inverse.
"""
from collections import Counter
import json
from alternate_cut import HERE, adapt, directed_matrix
from rectangle_barrier import base, expansion


def demo():
    n,arcs=base(1);C=[0,8,16,2,10,18];base_adj=[set() for _ in range(n)]
    for a,b in arcs:base_adj[a].add(b);base_adj[b].add(a)
    for H in C[1::2]:
        w,=base_adj[H]-set(C)
        for u in sorted(base_adj[w]-set(C)):
            third,=base_adj[w]-{u,H}
            clamps=[(H,w),(u,w),(w,third)]+[(s,u) for s in base_adj[u]-{w}]
            o=adapt(n,arcs,C,clamps)
            if o is None:continue
            active=set(C[::2])|{H,u};z=sum(1<<v for v in active)
            assert all((r&z).bit_count()%2==0 for r in directed_matrix(n,o))
            adj,color,cells,ports,index,_=expansion(n,o)
            X={v for a in active for v in ports[a] if color[v]==0}
            R=[]
            for v in sorted(X):
                for s in adj[v]&X:
                    if v<s:R.append((v,s))
            for c in cells:
                if color[c[0]]!=1:continue
                ends=[sorted(adj[v]&X) for v in c]
                assert sum(map(len,ends))%2==0
                if len(c)==2 and len(ends[0])==1:
                    R.append((ends[0][0],c[0],c[1],ends[1][0]))
                else:
                    for v,es in zip(c,ends):
                        if es:R.append((es[0],v,es[1]))
            assert Counter(x for r in R for x in (r[0],r[-1]))=={x:3 for x in X}
            inside=[v for r in R for v in r[1:-1]]
            assert len(set(inside))==len(inside) and X.isdisjoint(inside)
            physical=[]
            for i,v in enumerate(C):
                a=index[v,C[i-1]];b=index[v,C[(i+1)%len(C)]];physical.append(a)
                if i%2==0 or v==H:physical.append(next(x for x in ports[v] if x not in (a,b)))
                physical.append(b)
            E={frozenset((a,b)) for r in R for a,b in zip(r,r[1:])}
            assert len(physical)==len(set(physical))==16
            assert all(frozenset((a,b)) in E for a,b in zip(physical,physical[1:]+physical[:1]))
            def canonical(v):return v if arcs[v//2]==o[v//2] else (v^1)
            ans={'base_arcs':o,'selected_X_cells':sorted(active),'head':H,'middle':w,'partner':u,
                 'physical_routes':[[canonical(v) for v in r] for r in R],
                 'physical_C16':[canonical(v) for v in physical]}
            (HERE/'one_sided_adapt.json').write_text(json.dumps(ans,indent=1)+'\n')
            print('same 96-vertex graph, global maximum cut, syndrome zero, selected cells',sorted(active),'branches',len(X),'routes',len(R),'canonical C16',ans['physical_C16'])
            return
    raise RuntimeError('no compatible exterior pair')


if __name__=='__main__':demo()
