"""Independent controls for the joint and recut argument. Python 3.10+."""
from itertools import combinations

assert __debug__


def masks(S):
    t=S
    while True:
        yield t
        if not t:
            return
        t=(t-1)&S


def graphs(n, excluded=()):
    edges=[e for e in combinations(range(n),2) if e not in excluded]
    for m in range(1<<len(edges)):
        adj=[0]*n
        for i,(x,y) in enumerate(edges):
            if m>>i & 1:
                adj[x] |= 1<<y
                adj[y] |= 1<<x
        boundary=[0]*(1<<n)
        for U in range(1,1<<n):
            v=U & -U
            boundary[U] = (boundary[U^v] | adj[v.bit_length()-1]) & ~U
        yield adj,boundary


def bits(m):
    while m:
        v=m & -m
        yield v.bit_length()-1
        m ^= v


def test_fans():
    # Slot Q = vertices 2..5. Poles 0,1. No extra pole edge is used.
    Q=60
    count=fans=bad_choices=0
    for adj,bd in graphs(6,[(0,1)]):
        if any(bd[U].bit_count()<2 for U in masks(Q) if U):
            continue
        if any(not (bd[U]&Q) for U in masks(Q) if U and U!=Q):
            continue
        count+=1
        def paths(p,stop):
            if stop>>p[-1]&1:
                yield p
                return
            for w in bits(adj[p[-1]]):
                if w not in p:
                    yield from paths(p+(w,),stop)
        traversals=list(paths((0,),2))
        length=max(map(len,traversals))-1
        for path in traversals:
            if len(path)-1!=length:
                continue
            stop=sum(1<<u for u in path)
            for w in bits(Q & ~stop):
                arms=list(paths((w,),stop))
                found=both=False
                for a,b in combinations(arms,2):
                    if set(a[1:]) & set(b[1:]):
                        continue
                    arc=abs(path.index(a[-1])-path.index(b[-1]))
                    assert len(a)+len(b)-2<=arc
                    if {a[-1],b[-1]}=={0,1}:
                        both=True
                        continue
                    inner=[t for t in (a,b) if t[-1] not in (0,1)]
                    assert inner and max(map(len,inner))-1<=length-2
                    found=True
                assert found
                fans+=1
                bad_choices+=both
    assert fans and bad_choices
    print("Six-site slots",count,"longest traversal and access tests",fans,
          "with a possible two-pole-only fan",bad_choices)


def test_separators():
    all5=31
    totals=[0,0,0]
    overlap=recut=0
    for adj,bd in graphs(5):
        for a in range(1,6):
            A=(1<<a)-1
            U=list(masks(all5^A))
            def rank(P,delset=0):
                return min(((P | bd[v]) & ~v & ~delset).bit_count()
                           for v in U if not v & delset)
            first=[rank(P) for P in range(32)]
            for X in range(32):
                d=X.bit_count()
                if d != first[X]:
                    continue
                cost={v:((X|bd[v])&~v).bit_count() for v in U}
                def largest(required):
                    threshold=min(cost[v] for v in U if v&required==required)
                    R=0
                    for v in U:
                        if v&required==required and cost[v]==threshold:
                            R |= v
                    assert cost[R]==threshold
                    return R
                for c in (1,2):
                    R=largest(0)
                    for allowance in range(c,0,-1):
                        chosen=R
                        for i in bits((X|bd[R])&~R&~A):
                            wanted=R|(1<<i)
                            if any(v&wanted==wanted and cost[v]<=cost[R]+allowance for v in U):
                                chosen|=1<<i
                        R=largest(chosen)
                    T=X|bd[R]
                    assert T.bit_count() <= (3 if c==1 else 7)*d
                    for P in masks(all5^X):
                        if first[X|P]<=d+c:
                            assert rank(P,T)<=c
                            totals[c]+=1
                            overlap+=bool(A&X and P)
            def core(deleted):
                alive=all5^deleted
                D=A&alive
                def walk(v,seen):
                    nonlocal D
                    for j in bits(adj[v]&alive&~seen):
                        if A>>j&1:
                            D |= seen
                        else:
                            walk(j,seen|1<<j)
                for i in bits(A&alive):
                    walk(i,1<<i)
                return D
            D=core(0)
            for Q in masks(D&~A):
                poles=bd[Q]&D
                if poles.bit_count()!=2 or not Q:
                    continue
                for T in masks(D):
                    D1=core(T)
                    assert D1&~D==0
                    if Q&D1:
                        # Rank in D-T, not the unrestricted original graph.
                        assert rank(poles,T|(all5^D))==2
                        recut+=1
    print("Common recut tests for allowances 1 and 2",totals[1:],
          "including nonempty extensions with start/target overlap",overlap)
    print("Surviving slot rank checks",recut)


def repeated_labels():
    # Suppress plain degree-two paths, retaining physical lengths.
    prices=(16,32,64)
    gaps=(3*2**10,3*2**13,3*2**16)
    y,z=-2,-1
    edges={}
    def add(u,v,d):
        edges.setdefault(u,{})[v]=edges.setdefault(v,{})[u]=d
    for j,P in enumerate(prices):
        v,t=3+2*j,4+2*j
        add(j,v,P//2-1)
        add(j,t,P//2-1)
        add(v,t,1)
        add(v,y,1)
        add(t,z,1)
        add(j,j+1 if j<2 else y,gaps[j])
    add(y,z,3)
    cycles=set()
    longest=0
    def walk(p,d):
        nonlocal longest
        if p[0]==0 and p[-1]==z:
            longest=max(longest,d)
        for w,v in edges[p[-1]].items():
            if w==p[0] and len(p)>=3:
                cycles.add(d+v)
            elif w not in p:
                walk(p+(w,),d+v)
    for u in edges:
        walk((u,),0)
    assert not any(d>=4 and not d&(d-1) for d in cycles)
    assert longest==sum(gaps)+3
    print("Repeated-label control",len(cycles),"distinct cycle lengths,",
          "opening prices",prices,"common label span 3, longest central passage",longest)


if __name__=="__main__":
    test_fans()
    test_separators()
    repeated_labels()
