"""Search a cubic graph for kernels whose physical links have length 1, 2 or 3."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
import runpy,sys

here=Path(__file__).resolve().parent
base=runpy.run_path(str(here.parent/'parity'/'parity_search.py'))
bits=base['bits']

def search(adj,maxk,minimum=1):
    n=len(adj);A=base['System'](adj,n)
    E=[(i,j) for i,ns in enumerate(adj) for j in bits(ns) if i<j]
    rhs=[(1<<x)^(1<<y) for x,y in E]
    # Precompute a linear particular solution and the parity of membership in
    # the column space for each candidate residual edge's boundary vector.
    def pre(z):
        s=sum(1<<p for p,(_,b) in zip(A.pivots,A.reduce) if (b&z).bit_count()%2)
        bad=sum(1<<j for j,(_,b) in enumerate(A.reduce[len(A.pivots):]) if (b&z).bit_count()%2)
        return s,bad
    precomp=[pre(z) for z in rhs]
    for k in range(maxk+1):
        out=[]
        for I in combinations(range(len(E)),k):
            w=syn=0
            for i in I:
                s,b=precomp[i];w^=s;syn^=b
            if syn:continue
            D=[E[i] for i in I]
            for S in A.coset(w):
                if S.bit_count()<minimum:continue
                if any((S>>x^S>>y)&1 for x,y in D):continue
                small=[(x,y) for x,y in D if S>>x&1];long=[(x,y) for x,y in D if not S>>x&1]
                used=[x for e in long for x in e]
                if len(set(used))!=2*len(long) or any((adj[x]&S).bit_count()!=1 for x in used):continue
                if sum((adj[x]&S).bit_count() for x in bits(S))!=2*len(small):continue
                # All other exterior sites have even (0 or 2) branch degree.
                out.append((S,small,long))
        print('odd edges',k,'candidates',len(out),Counter((len(i),len(j)) for S,i,j in out),flush=True)
        if out:return out
    return []

def kernel(adj,S,short,long):
    routes=[(x,y) for x,y in short]
    leaves={v for e in long for v in e}
    for x,y in long:
        r,=bits(adj[x]&S);s,=bits(adj[y]&S);routes.append((r,x,y,s))
    for y,N in enumerate(adj):
        if S>>y&1 or y in leaves:continue
        z=list(bits(N&S))
        if z:
            assert len(z)==2;routes.append((z[0],y,z[1]))
    deg=Counter(x for e in routes for x in (e[0],e[-1]))
    assert all(deg[x]==3 for x in bits(S))
    return routes

def dyadic_cycle(routes,require_odd=False):
    adj=defaultdict(list)
    for j,r in enumerate(routes):
        adj[r[0]].append((j,r));adj[r[-1]].append((j,tuple(reversed(r))))
    for t in (4,8,16,32,64,128):
        for v in list(adj):
            def rec(x,S,path,macro,used):
                for j,arm in adj[x]:
                    y=arm[-1]
                    if j in used or len(path)+len(arm)-2>t:continue
                    if y==v:
                        full=path+list(arm[1:-1])
                        if len(full)==t and (not require_odd or any(x%2 for x in macro+[len(arm)-1])):
                            assert len(set(full))==t
                            return full,macro+[len(arm)-1]
                        continue
                    if y<v or y in S:continue
                    r=rec(y,S|{y},path+list(arm[1:]),macro+[len(arm)-1],used|{j})
                    if r:return r
                return None
            r=rec(v,{v},[v],[],set())
            if r:return r

if __name__=='__main__':
    G=base['graph6'](Path(sys.argv[1]).read_text())
    out=search(G,int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 1)
    for S,i,j in out:
        cyc=dyadic_cycle(kernel(G,S,i,j))
        if cyc:
            print('witness',list(bits(S)),i,j,cyc);break
