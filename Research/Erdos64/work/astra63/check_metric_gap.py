"""Independent direct checks for metric_gap.md. Python 3.10+, no -O."""
from itertools import combinations
from math import gcd

assert __debug__


def add(G,x,y):
    assert x!=y and x not in G[y] and y not in G[x]
    G[x].add(y)
    G[y].add(x)


def distances(G,root,avoid=-1,limit=None,omit=None):
    todo=[root]
    dist={root:0}
    for x in todo:
        if limit is not None and dist[x]>=limit:
            continue
        for y in G[x]:
            if y==avoid or y in dist or (x,y)==omit:
                continue
            todo.append(y)
            dist[y]=dist[x]+1
    return dist


def explicit():
    G=[set() for _ in range(7)]
    for i,j in [(0,3),(0,4),(0,6),(1,6),(2,5),(2,6)]:
        add(G,i,j)
    for i in range(6):
        u=i
        for j in range(8):
            G.append(set())
            add(G,u,len(G)-1)
            u=len(G)-1
        add(G,u,i+1)
    n=len(G)
    assert n==55
    assert all(len(distances(G,int(i==0),avoid=i))==n-1 for i in range(n))
    dist=[distances(G,x) for x in range(n)]
    diameter=max(max(d.values()) for d in dist)
    paths,cycles,isometric,induced=set(),set(),set(),set()
    def path(p):
        if p[-1]==6:
            paths.add(len(p)-1)
            return
        for x in G[p[-1]]-set(p):
            path(p+(x,))
    def cycle(p):
        l=len(p)
        if l>=3 and p[0] in G[p[-1]] and p[1]<p[-1]:
            cycles.add(l)
            if all(len(G[x].intersection(p))==2 for x in p):
                induced.add(l)
            if all(dist[p[i]][p[j]]==min(j-i,l-j+i)
                   for i,j in combinations(range(l),2)):
                isometric.add(l)
        for x in G[p[-1]]-set(p):
            if x>p[0]:
                cycle(p+(x,))
    path((0,))
    for i in range(n):
        cycle((i,))
    L=sorted(paths)
    gap=max(y-x for x,y in zip(L,L[1:]))
    assert not any(d&(d-1)==0 for d in cycles)
    assert L==[1,10,11,12,19,20,21,28,29,30,54]
    assert gap==24 and diameter==11 and isometric=={11,12,13}
    print('Order',n,'diameter',diameter,'maximum gap',gap)
    print('Terminal lengths',L)
    print('Simple cycles',sorted(cycles))
    print('Induced cycles',sorted(induced))
    print('Isometric cycles',sorted(isometric))


def stations():
    r=4
    x=[2*r*i for i in range(r)]
    m=x[-1]
    g=[{} for _ in range(m+1)]
    def put(a,b,d):
        assert a!=b and a not in g[b]
        g[a][b]=g[b][a]=d
    for i in range(m):
        put(i,i+1,14)
    for a,b in combinations(x,2):
        put(a,b,6 if (a,b)==(0,m) else 7)
    for i in range(m+1):
        if i not in x:
            j=min(range(r),key=lambda j:abs(i-x[j]))
            put(i,x[(j+1)%r],7)
    values={4}
    def visit(u,used,d,links):
        if u==m:
            assert links==m or m-links>=r
            values.add(d+2)
            return
        for v,c in g[u].items():
            if v not in used and c!=6:
                visit(v,used|{v},d+c,links+(c==14))
    visit(0,{0},0,0)
    ans=sorted(values)
    assert {4,16,23}<=values and ans[-1]-ans[-2]>=7*r
    print('Four stations, coprime variant, top terminal prices',ans[-2:])


def switched(g,k):
    n=2**k+1
    assert n-1>4*(2*3**(g-1)-1)
    G=[set() for _ in range(n)]
    for x in range(n):
        add(G,x,(x+1)%n)
    P=list(range(0,n,2))+list(range(3,n,2))+[1]
    assert sorted(P)==list(range(n)) and P[0]==0 and P[-1]==1
    for x,y in zip(P,P[1:]):
        add(G,x,y)
    moves=[]
    for r in range(3,g):
        # No new cycle of length <= r can be created during this pass.
        count=0
        for a,b in list(zip(P,P[1:])):
            if b not in G[a]:
                continue
            if b not in distances(G,a,limit=r-1,omit=(a,b)):
                continue
            blocked=set(distances(G,a,limit=g-1))|set(distances(G,b,limit=g-1))
            j=next(j for j,(u,v) in enumerate(zip(P,P[1:]))
                   if u not in blocked and v not in blocked)
            i=min(P.index(a),P.index(b))
            i,j=sorted((i,j))
            a,b,c,d=P[i],P[i+1],P[j],P[j+1]
            for x,y in [(a,b),(c,d)]:
                G[x].remove(y)
                G[y].remove(x)
            add(G,a,c)
            add(G,b,d)
            P[i+1:j+1]=P[i+1:j+1][::-1]
            count+=1
        moves.append(count)
        assert all(y not in distances(G,x,limit=r-1,omit=(x,y)) for x,y in zip(P,P[1:]))
    assert sorted(P)==list(range(n))
    assert P[0]==0 and P[-1]==1
    assert all(G[x].issuperset({(x+1)%n,(x-1)%n}) for x in range(n))
    assert all(y in G[x] and (x-y)%n not in (1,n-1) for x,y in zip(P,P[1:]))
    L=2**(k+1)
    assert gcd(n-2,(n-1)*L-1)==1
    print('Mixed core girth at least',g,'order',n,'switches',moves)


if __name__=='__main__':
    explicit()
    stations()
    switched(4,8)
    switched(5,10)
