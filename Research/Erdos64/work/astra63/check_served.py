"""Independent finite controls for the served-site inequalities.

Only the standard library. Checks all markings of all labelled graphs
through six vertices after the stated exclusions, and further marked
fixtures. Counts and finite bookkeeping, no asymptotic inference.
"""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random

stats=Counter()
rng=Random(2026123107)
def graph(n,E):
    g=[set()for _ in range(n)]
    for u,v in E:
        assert u!=v and v not in g[u]
        g[u].add(v);g[v].add(u)
    return g

def paths(g,v,d):
    stack=[(v,{v})]
    while stack:
        u,vis=stack.pop()
        if len(vis)==d+1:
            yield u,vis
        else:
            stack.extend((w,vis|{w})for w in g[u]-vis)

def exclude(g):
    for v in range(len(g)):
        for d in (3,7):
            if d>=len(g):continue
            if any(u in g[v]for u,_ in paths(g,v,d)):return True
    return False

def conflicts(g):
    return [{u for d in (2,6)for u,_ in paths(g,i,d)}for i in range(len(g))]

def comps(g,S):
    S=set(S)
    while S:
        q=[S.pop()];c=set(q)
        while q:
            a=g[q.pop()]&S
            c.update(a);q.extend(a);S-=a
        yield c

def check(g,M,exact=False):
    stats['marked cases']+=1
    def p(v):
        a=g[v]&M
        assert len(a)==1
        return min(a)
    S={v for v,e in enumerate(g)if v not in M and e&M and len(e)>=3}
    U=set(range(len(g)))-S-M
    b=sum(len(g[m])<2 for m in M)
    I={s for s in S if not g[s]&S}
    L={s for s in S if len(g[s]&S)==1}
    t=0
    for k in comps(g,S):
        assert not any(vis<=S for x in k for y,vis in paths(g,x,5))
        if sum(len(g[x]&k)for x in k)==2*len(k):
            t+=1
        elif len(k)>1:
            assert len(k)<=4*len(k&L)
    assert 2*t<=b+len(U)+len(I)+len(L)
    stats['triangle components']+=t
    parent=list(range(len(g)))
    def rep(v):
        while parent[v]!=v:v=parent[v]
        return v
    # Test the full bipartite incidence forest, no pruning.
    for s in S:
        for u in g[s]&U:
            assert rep(s)!=rep(u)
            parent[rep(s)]=rep(u)
    assert len(I)<=len(U)
    who={x:min(g[x]&U)for x in L}
    cnt=Counter(who.values())
    for u in U:
        assert len((S-I)&g[u])<=2
    assert max(cnt.values(),default=0)<=2
    assert 2*len(I)+len(L)<=2*len(U)
    assert 2*len(S)<=19*len(U)+3*b
    assert len(g)<=18*len(U)+4*b

    if all(len(g[m])<=2 for m in M):
        stats['marks through degree two']+=1
        k={u:len(g[u]&S)for u in U}
        D={u for u in U if k[u]==0 or len(g[u])<3}
        P={u for u in U-D if k[u]==1}
        R={u for u in U if k[u]>=2}
        for u in U:
            assert len(g[u]&R)<=1
            assert len([x for x in g[u]&U if k[x]])<=2
        for c in comps(g,P):
            assert len(c)<=6 and sum(len(g[x]&c)for x in c)==2*len(c)-2
        assert len(P)<=6*len(D)
        assert sum(k[u]>=3 for u in U)<=sum(k[u]==1 for u in U)
        good={u for u in U-D if k[u]==2 and g[u]&R}
        assert len(U-good)<=22*len(D)
        assert all(g[u]&S<=I for u in good)
        assert len(U)<=66*len(D)
        assert len(g)<=1188*len(D)+4*b
        stats['surviving rich sites']+=len(good)
    if all(len(g[m])==2 for m in M):
        stats['all marks bivalent']+=1
        W={v for v in U if g[v]&M}
        assert 2*len(M)<=3*(len(U)+len(W))
        # Repeat the forest bookkeeping after choosing just the required
        # incidences. All two-neighbor choices in the small family.
        cases=[{}]
        for s in I:
            opts=list(combinations(sorted(g[s]&U),2))
            if not exact:opts=opts[:1]
            cases=[{**c,s:uv}for c in cases for uv in opts]
        for records in cases:
            root=list(range(len(g)))
            def group(u):
                while u!=root[u]:u=root[u]
                return u
            for u,v in records.values():root[group(u)]=group(v)
            n=Counter(group(u)for u in who.values())
            assert all(x<=2 for x in n.values())
            stats['selected forest tests']+=1
            stats['paired leaves']+=sum(x for x in n.values()if x==2)
            assert all(len(c)<=1 or len(c&L)>0 or len(c)==3 for c in comps(g,S))
            assert all(not vis<=S for v in S for u,vis in paths(g,v,4))
            if S and all(not g[x]&U for x in S):assert I==L==set()

def labelled():
    for n in range(1,7):
        E=list(combinations(range(n),2))
        for a in range(1<<len(E)):
            g=graph(n,[e for i,e in enumerate(E) if (a>>i)&1])
            if exclude(g):continue
            stats['small square-free graphs']+=1
            bans=conflicts(g)
            for b in range(1<<n):
                M={i for i in range(n) if b>>i&1}
                if not any(bans[m]&M for m in M):check(g,M,True)

def fixture(g,M):
    assert not exclude(g)
    bans=conflicts(g)
    assert not any(bans[m]&M for m in M)
    check(g,M)
    stats['extra fixtures']+=1

def bank():
    # A double star of unmarked centers, marked at the opposite arm.
    U=range(8)
    E=[(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(1,7)]
    edges=[];n=16
    for i,j in E:
        edges.extend([(i,n),(n,n+1),(n+1,j),(n,8+j),(n+1,8+i)])
        n+=2
    # The apparently viable loaded star fails the six-step comparison.
    demo=graph(n,edges)
    assert not exclude(demo)
    assert all(y in demo[x] for x,y in zip([8,17,16,9,25,24],[17,16,9,25,24,13]))
    print("rejected loaded-star path", [8,17,16,9,25,24,13])
    # A pure triangle with a single remote contact per corner, continued
    # to private leaves.
    e=[(0,1),(1,2),(2,0)]
    for i in range(3):
        e.extend([(i,3+i),(3+i,6+i),(6+i,9+i),(6+i,12+i)])
    fixture(graph(15,e),{3,4,5})

def extras():
    bank()
    for _ in range(500):
        n=rng.randint(7,24)
        E=[]
        for i in range(1,n):
            E.append((i,rng.randrange(i)))
        for _ in range(n//3):
            x,y=sorted(rng.sample(range(n),2))
            if (x,y)in E or (y,x)in E:continue
            if not exclude(graph(n,E+[(x,y)])):E.append((x,y))
        g=graph(n,E)
        bans=conflicts(g)
        for mode in (0,1):
            p=list(range(n));rng.shuffle(p);M=set()
            for x in p:
                if mode and len(g[x])!=2:continue
                if not bans[x]&M:M.add(x)
            fixture(g,M)

if __name__=='__main__':
    labelled()
    extras()
    print(dict(sorted(stats.items())))
    print('served checks passed')
