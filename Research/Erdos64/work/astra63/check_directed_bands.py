"""Structural controls on actual simple graphs. Run python -B check_directed_bands.py.

All graphs through seven vertices are covered up to isomorphism. Synthetic
price controls below do not assert physical realizability or dyadic avoidance.
"""
from collections import Counter
from heapq import heappush, heappop
from itertools import combinations, product


def edge(u,v):
    return (u,v) if u<v else (v,u)


def graphs(n,log):
    """One representative per orbit under adjacent transpositions.

    A mask labels a subset of the edges of K_n. The precomputed low and
    high tables simply accelerate relabeling. No graph property is used
    to prune an orbit until every member has been accounted for.
    """
    edges=list(combinations(range(n),2))
    N=1 << len(edges)
    tables=[]
    for k in range(n-1):
        perm=list(range(n))
        perm[k],perm[k+1]=perm[k+1],perm[k]
        img=[1 << edges.index(edge(perm[x],perm[y])) for x,y in edges]
        def transform(m):
            return sum(img[i] for i in range(len(edges)) if m>>i & 1)
        tables.append(([transform(x) for x in range(min(N,1024))],
                       [transform(y<<10) for y in range(max(N>>10,1))]))
    seen=bytearray(N)
    for m in range(N):
        if seen[m]:continue
        seen[m]=1
        todo=[m]
        for x in todo:
            a,b=x&1023,x>>10
            for lo,hi in tables:
                z=lo[a]|hi[b]
                if not seen[z]:
                    seen[z]=1
                    todo.append(z)
        log['unlabeled']+=1
        log['labeled']+=len(todo)
        yield {e for i,e in enumerate(edges) if m>>i & 1}
    assert all(seen)
    assert log['labeled']==N
    assert log['unlabeled']=={4:11,5:34,6:156,7:1044}[n]


def graph(V,E):
    g={v:set() for v in V}
    for u,v in E:
        assert u!=v
        g[u].add(v)
        g[v].add(u)
    return g


def reach(g,s,V):
    todo=[s]
    used={s}
    for x in todo:
        fresh=(g[x]&V)-used
        todo.extend(fresh)
        used.update(fresh)
    return used


def connected(g,V):
    return bool(V) and reach(g,next(iter(V)),V)==V


def three(g):
    V=set(g)
    return (len(V)>=4 and min(map(len,g.values()))>=3 and
            all(connected(g,V-{u,v}) for u,v in combinations(V,2)))


def paths(g,s,t,allowed=None):
    def grow(x,P,unused):
        if x==t:
            yield P
            return
        for y in g[x]&unused:
            yield from grow(y,P+(y,),unused-{y})
    return grow(s,(s,),(set(g) if allowed is None else allowed)-{s})


def walk(P):
    return [edge(a,b) for a,b in zip(P,P[1:])]


def arcs(Ps):
    return {(a,b) for P in Ps for a,b in zip(P[1:-1],P[2:-1])}


def strong_parts(V,arcs):
    g={u:set() for u in V}
    for u,v in arcs:g[u].add(v)
    R={u:reach(g,u,V) for u in V}
    return {frozenset(v for v in R[u] if u in R[v]) for u in V}


def cuts(V,E,x,y):
    def cut(S):
        return {e for e in E if (e[0] in S)!=(e[1] in S)}
    mid=V-{x,y}
    return [S for k in range(1,len(mid))
            for A in combinations(mid,k)
            if len(cut(S:=set(A)|{x}))==3]


def orientation(V,E,x,y,log):
    G=graph(V,E)
    e=edge(x,y)
    g=graph(V,E-{e})
    Ps=list(paths(g,x,y))
    assert set().union(*(set(walk(P)) for P in Ps))==E-{e}
    pieces=strong_parts(V-{x,y},arcs(Ps))
    cs=cuts(V,E,x,y)
    log['oriented']+=1
    log['proper' if cs else 'uncut']+=1
    assert (len(pieces)==1)==(not cs)
    S=[{x}]+cs+[V-{y}]
    assert all(a<b for a,b in zip(S,S[1:]))
    bands=[{x}]+[b-a for a,b in zip(S,S[1:])]+[{y}]
    assert set(map(frozenset,bands[1:-1]))==pieces
    assert all(connected(g,B) for B in bands)
    stages={u:i for i,B in enumerate(bands) for u in B}
    assert all(abs(stages[u]-stages[v])<=1 for u,v in E-{e})
    seams=[]
    for i,B in enumerate(bands[:-1]):
        A=bands[i+1]
        seam=[(u,v) for u in sorted(B) for v in sorted(A) if v in g[u]]
        seams.append(seam)
        assert len(seam)==(len(G[x])-1 if i==0 else
                           len(G[y])-1 if i==len(bands)-2 else 2)
        for j,X in enumerate((B,A)):
            if len(X)>1:
                assert len({p[j] for p in seam})==len(seam)
    # Check the exact crossing edges on both sides of every local passage.
    images=[set() for _ in bands]
    for P in Ps:
        h=[stages[u] for u in P]
        assert all(b-a in (0,1) for a,b in zip(h,h[1:]))
        for i,B in enumerate(bands[1:-1],1):
            a=h.index(i)
            b=h.index(i+1)
            images[i].add(((P[a-1],P[a]),P[a:b],(P[b-1],P[b])))
    for i,B in enumerate(bands[1:-1],1):
        assert len(B)>=2
        left={b:a for a,b in seams[i-1]}
        right={a:b for a,b in seams[i]}
        cap={(u,v) for u,v in E if u in B and v in B}
        cap|={(-2,v) for v in left}|{(-1,v) for v in right}
        H=B|{-2,-1}
        assert three(graph(H,cap|{(-2,-1)}))
        assert not cuts(H,cap|{(-2,-1)},-2,-1)
        local=list(paths(graph(H,cap),-2,-1))
        assert len(strong_parts(B,arcs(local)))==1
        projected={((left[P[1]],P[1]),P[1:-1],(P[-2],right[P[-2]]))
                   for P in local}
        assert projected==images[i]
        log['bands']+=1
        log['local lifts']+=len(projected)
        if set(left)&set(right):log['shared contacts']+=1
    if len(G[x])==len(G[y])==3:
        log['degree-three markings']+=1
        assembly(g,Ps,bands,seams,log)


def circumference(g):
    # A cycle is represented by a path between adjacent vertices
    # with at least two edges, followed by the closing edge.
    return max(len(P) for x in g for y in g[x] if x<y
               for P in paths(g,x,y) if len(P)>=3)


def prices(g,Ps,bands,seams,log):
    E={edge(u,v) for u in g for v in g[u]}
    M=circumference(g)
    L=M*M
    s,t=Ps[0][0],Ps[0][-1]
    # Strongly unequal synthetic prices. Active price [d,2d+1],
    # with a mix of bare slots on the second pass.
    for typ in (0,1):
        low={a:1+((37*a[0]+19*a[1])%11)**7 for a in E}
        bare=set()
        if typ:
            bare={a for a in E if (a[0]+a[1])%3==1}
            for a in bare:low[a]=1
        high={a:1 if a in bare else 2*low[a]+1 for a in E}
        d=min(sum(low[z] for z in walk(P)) for P in Ps)
        p=max(sum(high[z] for z in walk(P)) for P in Ps)
        q=p-2*d
        if q<3: continue
        T=q+L
        D={s:0}
        pq=[(0,s)]
        while pq:
            h,u=heappop(pq)
            if D[u]!=h:continue
            for v in g[u]:
                r=h+low[edge(u,v)]
                if v not in D or D[v]>r:
                    D[v]=r
                    heappush(pq,(r,v))
        assert D[t]==d
        for P in Ps:
            assert len(P)-1<=L
            for u,v in zip(P,P[1:]):
                assert 0<=2*(low[edge(u,v)]+D[u]-D[v])<=T
        for B in bands:
            assert max(D[u] for u in B)-min(D[u] for u in B)<=L*T
            for e in E:
                if set(e)<=B:
                    assert low[e]<=(L+1)*T and high[e]<=(2*L+3)*T
        for e,f in seams:
            assert abs(low[edge(*e)]-low[edge(*f)])<=(2*L+1)*T
        log['price tests']+=1


def assembly(g,Ps,bands,seams,log):
    prices(g,Ps,bands,seams,log)
    for i,((a,c),(b,d)) in enumerate(seams):
        menus=[]
        turns=[]
        for B,u,v in ((bands[i],a,b),(bands[i+1],c,d)):
            if len(B)==1:
                assert u==v
            else:
                assert u!=v
                k=sum(max(0,3-int(z in {u,v})-len(g[z]&B)) for z in B)
                assert k<=2
            T=list(paths(g,u,v,B))
            assert T
            turns.append(T)
            menus.append({len(P)-1 for P in T})
        for P,Q in product(*turns):
            C=P+Q[::-1]
            assert len(C)==len(set(C))>=3
            assert all(v in g[u] for u,v in zip(C,C[1:]+C[:1]))
            log['seam cycles']+=1
        # Test interval absorption only when the two actual turn
        # menus meet the required excess bound. Skeleton cycles are
        # allowed to be dyadic in this topological graph check.
        if any(max(m)-2*min(m)<-2 for m in menus):
            log['outside turn bound']+=1
            continue
        lows=sum(min(m) for m in menus)
        # Tune the summed lower price to exactly one past a power.
        H=1<<40
        lo1,lo2=H,H+1-lows
        S=lo1+lo2
        offsets=sorted({u+v for u,v in product(*menus)})
        assert all(j-i<=S+3 for i,j in zip(offsets,offsets[1:]))
        assert S+offsets[0]==2*H+1
        assert 2*S+2+offsets[-1]>=4*H
        assert any(S+w<=4*H<=2*S+2+w for w in offsets)
        log['seam absorption']+=1



def nested():
    """Actual 3-connected chains with two to five proper cuts."""
    log=Counter()
    for k in range(3,7):
        # Singleton ends x,y. Each of k bands has two sites joined
        # by a rung. Two sites on every middle band are contacts
        # of both neighboring seams.
        x,y=0,2*k+1
        V=set(range(y+1))
        E={(x,y),(0,1),(0,2),(2*k-1,y),(2*k,y)}
        for j in range(k):
            u=2*j+1
            E.add((u,u+1))
            if j:
                E.add((u-2,u))
                E.add((u-1,u+1))
        assert three(graph(V,E))
        assert len(cuts(V,E,x,y))==k-1
        for a,b in ((x,y),(y,x)):
            orientation(V,E,a,b,log)
    assert log['bands']==log['shared contacts']==36
    return sorted(log.items())


def constants():
    cases=0
    for M in [*range(3,55),257,2**16,2**80]:
        L=M*M
        H=2*L*L*(2*L+3)+1
        p0=32*M**9
        assert M+1+H*M*(L+2)<=p0
        for R in (1,3,10,1<<100):
            W=1000*R*M*p0
            assert W==32000*R*M**10
            assert (1<<40)*(4*R)**2*(M*M*W)**9 < (1<<179)*R**11*M**108
            for q in (3,9,17,2**94):
                T=q+L
                C=L*(2*L+3)*T
                assert C+1-(2*L+1)*T>1
                assert 2*L*C+q<=H*T
                cases+=1
    # Signed excess lower bound at two disjoint band turns. Test
    # every attainable spare loss -2,...,0 and both low parities,
    # including the tight case where the next power is the upper end.
    tight=tests=0
    for n in (7,20,128):
        H=1<<n
        for x,y in product(range(1,12),repeat=2):
            for a,b in product(range(-2,1),repeat=2):
                if x+a<0 or y+b<0:continue
                S=H+1-x-y
                low=S+x+y
                high=2*S+2+2*x+a+2*y+b
                assert low==H+1 and high>=2*H
                tests+=1
                tight+=int(high==2*H)
    assert tight
    return cases,tests,tight


def negative():
    # Triangular prism, with marker crossing the matching cut.
    E={(0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(0,3),(1,4),(2,5)}
    V=set(range(6))
    assert three(graph(V,E))
    assert cuts(V,E,0,3)==[{0,1,2}]
    Ps=list(paths(graph(V,E-{(0,3)}),0,3))
    A=arcs(Ps)
    assert all(sum(e in {(1,4),(2,5)} for e in walk(P))==1 for P in Ps)
    assert strong_parts(V-{0,3},A)=={frozenset({1,2}),frozenset({4,5})}
    assert (1,4) in A and (4,1) not in A
    return len(Ps),sorted(A)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled')
    print('negative control, prism 0->3, paths and arcs',negative(),flush=True)
    total=Counter()
    for n in range(4,8):
        log=Counter()
        V=set(range(n))
        for E in graphs(n,log):
            if not three(graph(V,E)):continue
            log['3-connected']+=1
            for u,v in sorted(E):
                orientation(V,E,u,v,log)
                orientation(V,E,v,u,log)
        total.update(log)
        print('n =',n,sorted(log.items()),flush=True)
    print('exhaustive total',sorted(total.items()))
    print('additional nested cases',nested())
    print('bound checks, seam endpoint checks, tight endpoints',constants())
