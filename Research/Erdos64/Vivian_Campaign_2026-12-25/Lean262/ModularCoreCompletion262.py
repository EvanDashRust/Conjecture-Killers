"""Independent finite controls for mixed 0/1 modular defect completion.
No third-party package. Python 3.10+, assertions on."""
from itertools import combinations_with_replacement, combinations
from functools import lru_cache
from random import Random

def cost(a,b,m):
    r=(a+b)%m
    return 0 if r==0 else 1 if r==m-1 else None

def residue_order(m):
    assert m>=3 and m%2
    return [0]+[(-((i+1)//2) if i%2 else i//2)%m for i in range(1,m)]

def interval(phi,m):
    """Allowed integer values of first edge count in symmetric flow."""
    order=residue_order(m)
    n=[phi.count(r) for r in order]
    lo,hi=0,n[0]
    a=0
    for i in range(1,m-1):
        a=n[i]-a
        if i%2: hi=min(hi,a)
        else: lo=max(lo,-a)
    # m-2 odd, final edge x=a-t
    lo=max(lo,a-n[-1])
    return order,n,lo,hi

def pair_by_flow(phi,m,single=False):
    order,n,lo,hi=interval(phi,m)
    if single:
        if len(phi)%2: return None
        lo += (n[0]-lo)%2
    if lo>hi:return None
    x=[lo]
    for k in range(1,m-1):x.append(n[k]-x[-1])
    assert all(z>=0 for z in x)
    loops=[n[0]-x[0],n[-1]-x[-1]]
    assert all(z>=0 for z in loops)
    pools=[[i for i,r in enumerate(phi) if r==a] for a in order]
    if single:
        other=pools
    else:
        other=[p[:] for p in pools]
    ans=[]
    for i,z in enumerate(x):
        for _ in range(z):
            ans.append((pools[i].pop(),other[i+1].pop(),cost(order[i],order[i+1],m)))
            if not single:
                ans.append((pools[i+1].pop(),other[i].pop(),cost(order[i+1],order[i],m)))
    for i,z in [(0,loops[0]),(m-1,loops[1])]:
        assert len(pools[i])==len(other[i])==z
        for _ in range(z//2 if single else z):
            ans.append((pools[i].pop(),other[i].pop(),cost(order[i],order[i],m)))
    assert not any(pools) and not any(other)
    if single:
        assert sorted(v for i,j,c in ans for v in (i,j))==list(range(len(phi)))
    else:
        assert sorted(i for i,j,c in ans)==sorted(j for i,j,c in ans)==list(range(len(phi)))
    assert all(c in (0,1) and (phi[i]+phi[j]+c)%m==0 for i,j,c in ans)
    return ans

def brute_cross(phi,m):
    match=[-1]*len(phi)
    def dfs(i,seen):
        for j,y in enumerate(phi):
            if j in seen or cost(phi[i],y,m) is None:continue
            seen.add(j)
            if match[j]<0 or dfs(match[j],seen):
                match[j]=i;return True
        return False
    return all(dfs(i,set()) for i in range(len(phi)))

def brute_single(phi,m):
    @lru_cache(None)
    def f(p):
        if not p:return True
        i=p[0]
        return any(cost(i,j,m) is not None and f(p[1:k]+p[k+1:]) for k,j in enumerate(p[1:],1))
    return f(tuple(phi))

def residue_controls():
    rows=0;cross_ok=single_ok=double_only=0
    for m in (3,5,7,9,11):
        count=0
        for d in range(9):
            for p in combinations_with_replacement(range(m),d):
                cross=pair_by_flow(p,m)
                single=pair_by_flow(p,m,True)
                assert (cross is not None)==brute_cross(p,m)
                assert (single is not None)==brute_single(p,m)
                cross_ok+=cross is not None;single_ok+=single is not None
                double_only+=cross is not None and single is None
                rows+=1;count+=1
        print('modulus',m,'multisets',count)
    print('total multiset tests',rows,'cross feasible',cross_ok,'single feasible',single_ok,'double-only',double_only)

class Graph:
    def __init__(self):self.adj=[]
    def v(self):self.adj.append(set());return len(self.adj)-1
    def link(self,a,b):
        assert a!=b and b not in self.adj[a]
        self.adj[a].add(b);self.adj[b].add(a)
    def edges(self):
        return [(a,b) for a,ns in enumerate(self.adj) for b in ns if a<b]

def clique_at(G,v):
    vs=[v]+[G.v() for _ in range(3)]
    for a,b in combinations(vs,2):G.link(a,b)
def fix_degrees(G,ports):
    for v in range(len(G.adj)):
        if v in ports:
            while len(G.adj[v])<2:
                w=G.v();G.link(v,w);clique_at(G,w)
            assert len(G.adj[v])==2
        elif len(G.adj[v])<3:clique_at(G,v)
    assert all(len(ns)==2 if v in ports else len(ns)>=3 for v,ns in enumerate(G.adj))

def star(phi,m):
    G=Graph();root=G.v();ports=[]
    for p in phi:
        v=root
        for _ in range(p or m):
            w=G.v();G.link(v,w);v=w
        ports.append(v)
    fix_degrees(G,ports)
    return G,ports

def line(d):
    G=Graph();ports=[G.v() for _ in range(d)]
    for a,b in zip(ports,ports[1:]):G.link(a,b)
    fix_degrees(G,ports)
    return G,ports

def prices(G,a,b):
    result=set()
    def dfs(v,seen,l):
        if v==b:result.add(l);return
        for w in G.adj[v]-seen:dfs(w,seen|{w},l+1)
    dfs(a,{a},0)
    return result

def complete(G,ports,phi,m,single):
    plan=pair_by_flow(phi,m,single)
    assert plan is not None
    copies=1 if single else 2
    n=len(G.adj)
    uf=list(range(copies*n))
    def find(x):
        while x!=uf[x]:x=uf[x]
        return x
    joins=[];zeros=0
    for i,j,c in plan:
        a,b=ports[i],ports[j]+(0 if single else n)
        if c==0:
            assert find(a)!=find(b)
            uf[find(b)]=find(a);zeros+=1
        else:joins.append((a,b))
    roots=sorted(set(map(find,range(copies*n))))
    ids={a:i for i,a in enumerate(roots)}
    lift={v:ids[find(v)] for v in range(copies*n)}
    H=Graph()
    for _ in roots:H.v()
    records={}
    for k in range(copies):
        for a,b in G.edges():
            aa,bb=a+k*n,b+k*n
            u,v=lift[aa],lift[bb]
            H.link(u,v)
            records[(u,v)]=(aa,bb,k);records[(v,u)]=(bb,aa,k)
    for aa,bb in joins:
        u,v=lift[aa],lift[bb]
        H.link(u,v)
        records[(u,v)]=(aa,bb,-1);records[(v,u)]=(bb,aa,-1)
    assert len(H.adj)==copies*n-zeros
    assert min(map(len,H.adj))>=3
    internal=cross=0
    def check_cycle(P):
        nonlocal internal,cross
        row=[records[(a,b)] for a,b in zip(P,P[1:]+P[:1])]
        c=any(k<0 for a,b,k in row) or any(x[1]!=y[0] for x,y in zip(row,row[1:]+row[:1]))
        if c:
            assert len(P)%m==0,(len(P),m,P,row)
            cross+=1
        else:internal+=1
    # All cycles: least vertex first and one orientation.
    for s in range(len(H.adj)):
        def go(P,seen):
            v=P[-1]
            for w in H.adj[v]:
                if w==s and len(P)>=3 and P[1]<v:check_cycle(P)
                elif w>s and w not in seen:go(P+[w],seen|{w})
        go([s],{s})
    return internal,cross,len(H.adj),zeros

def physical_controls():
    rng=Random(262)
    trials=0;internal=cross=zeros=0;one=two=0
    data=[]
    for m in (3,5,7):
        for _ in range(35):
            d=rng.randrange(1,6)
            phi=[rng.randrange(m) for _ in range(d)]
            if pair_by_flow(phi,m) is None:continue
            G,P=star(phi,m)
            data.append((G,P,phi,m))
    data.extend([(*line(1),[0],3),(*line(2),[0,1],3),
                 (*line(3),[1,0,1],3),
                 (*line(2),[2,2],3)])
    for G,P,phi,m in data:
        for i,j in combinations(range(len(P)),2):
            assert prices(G,P[i],P[j])
            assert all((x-phi[i]-phi[j])%m==0 for x in prices(G,P[i],P[j]))
        for single in (False,True):
            if pair_by_flow(phi,m,single) is None:continue
            a,b,n,z=complete(G,P,phi,m,single)
            internal+=a;cross+=b;zeros+=z;trials+=1
            one+=single;two+=not single
    print('physical builds',trials,'one copy',one,'two copy',two,'identifications',zeros)
    print('enumerated internal cycles',internal,'crossing cycles',cross)

def deficit(G,U):
    return sum(max(0,3-len(G.adj[v]&U)) for v in U)
def deficit_controls():
    rng=Random(262)
    strict=0;N=12000
    for _ in range(N):
        n=rng.randrange(2,35);G=Graph()
        for _ in range(n):G.v()
        for a,b in combinations(range(n),2):
            if rng.randrange(7)==0:G.link(a,b)
        W=set(rng.sample(range(n),rng.randrange(1,n+1)))
        U=set(rng.sample(sorted(W),rng.randrange(1,len(W)+1)))
        k={v:len(G.adj[v]&U) for v in W-U}
        V=U|{v for v,t in k.items() if t>=2}
        intrinsic=sum(max(0,3-len(G.adj[v]&W)) for v in U)
        cap=sum(1<=t<=2 for t in k.values())
        actual=deficit(G,V)
        assert actual<=intrinsic+cap
        strict+=actual<intrinsic+cap
    assert 2**8424 < (2*8424)**600 and 2**8425 > (2*8425)**600
    assert 3*2808==8424 and 3*2809>8425
    print('optimized deficit controls',N,'strict',strict,'threshold verified')

if __name__=='__main__':
    assert __debug__
    residue_controls()
    physical_controls()
    deficit_controls()
