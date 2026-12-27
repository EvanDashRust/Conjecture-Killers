"""Symbolic unit-path expansion plus an exact physical check of a finite test radius.
The order of a unit expansion is huge, so record subdivision lengths as integers.
Requires check_petersen_incidence.py in the same folder. Python 3.10+.
"""
from check_petersen_incidence import G,T,paths,menu,dyad,n,E
from itertools import combinations, product
from collections import defaultdict
from functools import cache
assert __debug__
@cache
def options(i,x,h,r):
    M=[]
    for j in T:
        if j==i:continue
        U=menu(i,j)
        for p in paths(x,j):
            if len(p)-1+h-r not in U and len(p)-1+h-r<=min(U)+1:
                M.append((p[1] if len(p)>1 else -1,p))
    return M

def link_tile():
    E0=[(0,1),(0,5),(1,6),(2,7),(2,11),(3,6),(3,8),(4,7),(4,9),(5,10),
        (5,11),(6,8),(7,9),(8,10),(9,10)]
    V=[set() for _ in range(12)]
    for x,y in E0:
        V[x].add(y)
        V[y].add(x)
    def step(x,y,p):
        if x==y:yield len(p)-1
        else:
            for z in V[x]:
                if z not in p:yield from step(z,y,p+(z,))
    lengths=set(step(1,2,(1,)))
    cycles={k+1 for x,y in E0 for k in step(x,y,(x,)) if k>1}
    assert all(any(k>1 for k in step(x,y,(x,))) for x,y in E0)
    assert lengths=={4,6,7,8} and not any(map(dyad,cycles))
    low=[x for x in range(12) if len(V[x])+(x in (1,2))==2]
    assert low==[0,3,4,11]
    assert all(len(V[x])+(x in (1,2))==3 for x in set(range(12))-set(low))
    assert all(x not in V[y] for x,y in combinations(low,2))
    print("link tile internal cycles",sorted(cycles),"prices",sorted(lengths),"independent lows",low)

def universal_check():
    total=turn=0
    for i,x,h,r in product(T,range(n),(0,1),range(1,17)):
        if i==x and h==1 and r==1:continue
        W=options(i,x,h,r)
        total+=1
        assert len({f for f,p in W})>=2
        if i in G[x] and r==1:
            assert any(i not in p for f,p in W)
            turn+=1
    # At r>=16 the forbidden expression never reaches zero.
    assert n-1+1-16<0
    print("internal-to-tree cases",total,"including",turn,"crossing turn cases")

def construct(R):
    # Grow through R+1 to test turns centered at radius R.
    H=R+1
    g=[set(N) for N in G]
    parent={};root={};depth={};children=defaultdict(list)
    def add(G,u):
        v=len(G);G.append({u});G[u].add(v)
        return v
    for i in T:
        todo=[i]
        depth[i]=0
        for u in todo:
            if depth[u]==H:continue
            for _ in range(1 if u==i else 2):
                v=add(g,u)
                root[v]=i;parent[v]=u;depth[v]=depth[u]+1
                children[u].append(v);todo.append(v)
    B=len(g)
    TR=range(n,B)
    assert all(len(a)==(1 if depth.get(i)==H else 3) for i,a in enumerate(g))
    ST=[(x,k) for x in TR if depth[x]==H for k in range(2)]
    def down(x,k):
        p=[x]
        while children[p[-1]]:
            p.append(children[p[-1]][k])
            k=0
        return tuple(p),k
    def up(x):
        u=parent[x]
        if u not in T:
            p,k=down(u,children[u].index(x)^1)
            return (x,)+p,k
        j=next(j for j in T if j!=u)
        q=min(paths(u,j),key=len)
        p,k=down(j,0)
        return (x,)+q[:-1]+p,k
    def interior(p):
        q,k=down(p[-1],0)
        return p[:-1]+q,k
    def ancestor(x,y):
        while y in parent:
            y=parent[y]
            if y==x:return True
        return False
    @cache
    def oldprices(a,b):
        # All simple old paths between terminal sites of the fanouts.
        if root[a]!=root[b]:
            return {2*H+t for t in menu(root[a],root[b])}
        k=0
        while a!=b:
            k+=2;a=parent[a];b=parent[b]
        return {k}
    W=[]
    P=defaultdict(list)
    def witness(A,C,h):
        p,k=A;q,m=C
        assert len(set(p+q))==len(p+q)
        assert (p[-1],k) in ST and (q[-1],m) in ST
        assert p[-1]!=q[-1] # all chosen leaves lie at distinct terminal sites
        a=len(p)+len(q)-2
        assert a+h not in oldprices(p[-1],q[-1]) and a+h<=min(oldprices(p[-1],q[-1]))+1
        W.append((A,C,h))
        f=p[1] if len(p)>1 else (p[0],k)
        last=q[1] if len(q)>1 else (q[0],m)
        P[p[0],q[0],h].append((f,last,set(p[1:]+q[1:])))
    for y in TR:
        i=root[y];r=depth[y]
        for x,h in product(range(n),(0,1)):
            if x==i and h and r==1:continue
            choices=options(i,x,h,r)
            f,p=choices[0]
            q=next(q for f2,q in choices if f2!=f)
            witness(interior(p),down(y,0),h)
            witness(interior(q),down(y,1),h)
            if i in G[x] and r==1:
                p=next(p for f,p in choices if i not in p)
                witness(interior(p),down(y,0),h)
    for y,z in combinations(TR,2):
        for h in (0,1):
            if h and z in g[y]:continue
            for k in range(2):
                # The lower label is shallower in a common rooted tree.
                assert not ancestor(z,y)
                if ancestor(y,z):
                    b=next(c for c in children[y] if c==z or ancestor(c,z))
                    A=down(y,1-children[y].index(b)) if k==0 else up(y)
                else:A=down(y,k)
                witness(A,down(z,k),h)
    for (x,y,h),M in P.items():
        assert len({f for f,t,S in M})>=2 and len({t for f,t,S in M})>=2
        # When common neighbors exist, ensure an arm-pair avoids the center.
        for i in g[x]&g[y]:assert any(i not in S for f,t,S in M)
    assert len(P)==sum(2-(y in g[x]) for x,y in combinations(range(B),2) if y>=n)
    for x in TR:
        if depth[x]==1:
            i=root[x]
            for v,h in product(G[i],(0,1)):assert any(i not in S for f,t,S in P[v,x,h])
    used=defaultdict(list)
    for j,((p,k),(q,m),h) in enumerate(W):
        used[p[-1],k].append((j,0))
        used[q[-1],m].append((j,1))
    # No extra link needed here. Add one to a different tree if an
    # implementation does not request at least one link at every slot.
    assert set(ST)==set(used)
    fan={}
    for (u,k),L in used.items():
        # Binary comb with one terminal leaf per request.
        v=add(g,u)
        Q=(v,)
        for label in L[:-1]:
            w=add(g,v)
            fan[label]=Q+(w,)
            v=add(g,v);Q+=(v,)
        fan[L[-1]]=Q
    N=len(g);K=len(W)
    bound=32*(K+1)*(N+1)
    Dmin=1<<bound.bit_length()
    assert Dmin>bound
    for j,((p,k),(q,m),h) in enumerate(W):
        a,b=fan[j,0],fan[j,1]
        t=len(p)+len(q)+len(a)+len(b)-2
        D=Dmin<<(5*j)
        L=D-h-t
        assert L>=32 and t<N
        m,r=divmod(L-1,5)
        assert m-1>=r and 5*(9*m+1+r)<=9*L
        assert 2*L>D and 9*D*32+N*5*31<10*D*31
        assert t+h not in {z+len(a)+len(b) for z in oldprices(p[-1],q[-1])}
        for path in (p+a,q+b):
            assert all(y in g[x] for x,y in zip(path,path[1:]))
        g[a[-1]].add(b[-1]);g[b[-1]].add(a[-1])
    assert all(len(Ns) in (2,3) for Ns in g) and all(len(Ns)==3 for Ns in g[:B])
    # All low sites of the compressed graph are leaves of the splitters.
    # Their mutual edges stand for long links between cubic tile ports.
    assert {i for i,Ns in enumerate(g) if len(Ns)==2}=={p[-1] for p in fan.values()}
    print("R",R,"marked through R+1",B,"branch stubs",len(ST),"requests",K,
          "compressed order",N,"first exponent",Dmin.bit_length()-1)
if __name__=='__main__':
    link_tile()
    universal_check()
    for r in (0,1,2):construct(r)
    print("OK")
