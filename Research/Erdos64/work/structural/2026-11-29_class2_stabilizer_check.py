"""Independent checker for local nonregular class-two actions, with physical vertices and lattice determinants."""
from itertools import combinations, product
from functools import lru_cache,reduce
from math import gcd
from pathlib import Path
import json

here=Path(__file__).resolve().parent
O=(0,0,0)

def check_file(f):
    a,b,c,q=map(int,f.stem.split('_')[2:]);L=(a,b,c)
    # Upper triangular coordinates (x,y,z), with cocycle x*y'.
    def mul(g,h):
        x,y,z=g;a,b,c=h;return x+a,y+b,(z+c+x*b)%q
    def power(g,k):
        x,y,z=g;return x*k,y*k,(z*k+x*y*(k*(k-1)//2))%q
    def diff(g,h):return mul(g,power(h,-1))
    def cv(g):
        x,y,z=g;return x,y,(z+x*y)%q
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    def pair(A):
        if not A:return 0,0,()
        # Horizontal lattice rank and determinant in its saturation.
        G=reduce(gcd,(abs(det(t,u)) for t,u in combinations(A,2)),0)
        if G:return 2,G,()
        h=reduce(gcd,(abs(t[i]) for t in A for i in (0,1)),0)
        if not h:return 0,0,()
        x,y,_=next(t for t in A if any(t[:2]))
        v=gcd(x,y);x//=v;y//=v
        if x<0 or (x==0 and y<0):x=-x;y=-y
        return 1,h,(x,y)
    def coeff(B,g):
        x,y,z=g
        if not B:return () if x==y==0 else None
        if len(B)==2:
            d=det(*B);a,b=det(g,B[1]),det(B[0],g)
            return None if a%d or b%d else (a//d,b//d)
        a,b,_=B[0]
        if det(B[0],g):return None
        h,k=(x,a) if a else (y,b)
        return None if h%k else (h//k,)
    def word(B,w):return reduce(mul,(power(t,k) for t,k in zip(B,w)),O)
    def member(B,g):
        h=coeff(B,g);return h is not None and word(B,h)==g
    @lru_cache(None)
    def possible(K):
        # A nontrivial commutator or horizontal relation of the generators
        # would give a nontrivial central power in a purported stabilizer.
        if any(det(t,u)%q for t,u in combinations(K,2)):return False
        r,h,_=pair(K)
        if r==len(K):return True
        assert r==len(K)-1
        if r==2:
            u,v,w=K;e=(det(v,w),det(w,u),det(u,v))
        elif r==1:
            j=0 if any(t[0] for t in K) else 1
            e=(K[1][j],-K[0][j])
        else:e=(1,)
        scale=reduce(gcd,e,0);e=tuple(v//scale for v in e)
        return word(K,e)==O
    raw=json.loads(f.read_text())
    node={tuple(map(cv,B)):(cv(w[0]),w[1]) for B,w in raw}
    assert len(node)==len(raw) and () in node
    signatures={}
    for B in node:
        sig=pair(B);assert sig[0]==len(B) and possible(B)
        signatures.setdefault(sig,[]).append(B)
    @lru_cache(None)
    def child(B,d):
        K=B+(d,)
        if not possible(K):return None
        sig=pair(K)
        for C in signatures.get(sig,[]):
            lifts=[coeff(C,g) for g in K]
            if any(h is None for h in lifts):continue
            # K's horizontal lattice is contained in C's and their finite
            # saturation indices agree. Check equality of central sections
            # up to conjugation via this 2-variable modular system.
            eq=[(g[0]%q,g[1]%q,(g[2]-word(C,h)[2])%q) for g,h in zip(K,lifts)]
            if any(all((x*v-y*u-r)%q==0 for x,y,r in eq) for u,v in product(range(q),repeat=2)):
                return C
        raise AssertionError(('missing stabilizer',f.name,B,d))
    adj={}
    for B,(st,W) in node.items():
        assert len(W)%2==0 and all(0<=a<3 and a!=W[i-1] for i,a in enumerate(W))
        length=sum(L[a] for a in W)
        assert length>=4 and not length&(length-1)
        sheets={};g=st
        for i,a in enumerate(W):
            side=i%2;s=1-2*side;steps=L[a]
            for j in range(steps):
                vertex=('end',side) if j==0 else (a,j if side==0 else steps-j)
                sheets.setdefault(vertex,[]).append(g)
                if (side==0 and j==steps-1) or (side==1 and j==0):
                    g=mul(g,(s*(a==1),s*(a==2),0))
        assert member(B,diff(g,st))
        D={diff(x,y) for U in sheets.values() for x,y in combinations(U,2)}
        assert all(not member(B,d) for d in D)
        adj[B]={child(B,d) for d in D}-{None}
    done=set();path=set()
    def visit(B):
        if B in done:return
        assert B not in path;path.add(B)
        for C in adj[B]:visit(C)
        path.remove(B);done.add(B)
    visit(())
    assert len(done)==len(node)
    return len(done)

if __name__=='__main__':
    total=0;files=0
    for f in sorted(here.glob('2026-11-29_stab_*.json')):
        if f.stem.rsplit('_',1)[1]=='2':continue
        total+=check_file(f);files+=1
    print('independently verified',files,'stabilizer DAGs and',total,'nodes')
