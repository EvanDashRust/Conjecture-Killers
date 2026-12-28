"""Controls for the finite unbounded-price predicate; no regional input assumed."""
from price_dfa import eq,ge,power
from functools import lru_cache
from itertools import combinations
from random import Random


def domain(t):
    return power(t)&ge(-4096,**{t:1})


def interval(t,x,a,b,c,d):
    # [a*t+b, c*t+d]
    return ge(-b,**{x:1,t:-a}) & ge(d,**{t:c,x:-1})


def common(t,x):
    return interval(t,x,1,2,2,-9)|interval(t,x,2,4,4,-9)


def core_label(n):
    T = interval('t','x',1,-2,2,-9)|interval('t','x',2,1,4,-9)
    if n==0:
        return T | eq(-3,x=1)
    if n==1:
        out=interval('t','x',1,1,2,-6)|interval('t','x',2,4,4,-6)
        for a in (3,4,6,7):
            out=out|eq(-a,x=1)
        return out
    assert n==2
    return (eq(-3,x=1)|interval('t','x',1,2,2,-1)|interval('t','x',2,1,4,-5))


def shift(R,k):
    # x in U+k
    tmp=(R&eq(-k,y=1,x=-1)).exists('x')
    return (tmp&eq(0,x=1,y=-1)).exists('y')


def hit(R,k):
    return (R&eq(-k,y=1,x=-1)&power('y')).exists('x').exists('y')


def core_tests():
    T=domain('t')
    choices=[core_label(n) for n in range(3)]
    # A three-price-word simulation using the ordinary fixed-set sum trick
    # n copies of {3,7} give prices 3n+4j, 0<=j<=n.
    count_image=(eq(0,x=1,n=-3,j=-4)&ge(n=1,j=-1)).exists('j')
    R=Random(290945)
    for _ in range(900):
        n=R.randrange(6000)
        x=R.randrange(60000)
        assert count_image.holds(x=x,n=n)==(3*n<=x<=7*n and (x-3*n)%4==0)
    # Existential completion may require more digits than a free variable.
    assert ge(-1,y=1,x=-4).exists('y').forall('x').holds()
    assert not power('y').forall('y').holds()
    for n,V in enumerate(choices):
        assert (T&common('t','x')).implies(V)
        # No charged singleton across any parameter covers an interval with
        # nonnegative excess after shifting by one.
        obstruction = (ge(-1,a=1)&
            ~(ge(1,x=1,a=-1)&ge(-1,a=2,x=-1)&~V).exists('x')).exists('a')
        assert (T&obstruction).empty()
        signature=[]
        for k in range(1,5):
            h=hit(V,k)
            assert T.implies(h) or (T&h).empty()
            signature.append(int(T.implies(h)))
        print('label',n,'charged hit shifts 1..4',signature,'states',V.size())
        assert signature == [[1,1,0,0],[1,1,0,1],[1,1,1,1]][n]
    # The only nonrejected one-exception K4 opened transition has z=0,
    # a side edge and label 0. The output includes label 1.
    K4=(shift(choices[0],3)|shift(choices[0],4)|eq(-3,x=1)|eq(-4,x=1))
    assert (T&choices[1]).implies(K4)

    both=common('t','x')&common('u','y')&eq(0,z=1,x=-1,y=-1)
    pair=both.exists('x').exists('y')
    hull=(ge(-4,z=1,t=-1,u=-1)&ge(-18,t=4,u=4,z=-1))
    assert (T&domain('u')&hull).implies(pair)
    # Treat the first pair by its proved hull with s=t+u.
    triple=(interval('s','x',1,4,4,-18)&common('u','y')
            &eq(0,z=1,x=-1,y=-1)).exists('x').exists('y')
    many=(ge(-6,z=1,s=-1,u=-1)&ge(-27,s=4,u=4,z=-1))
    assert (ge(-8192,s=1)&domain('u')&many).implies(triple)
    print('all scaled pair and triple hull tests passed, projected states',pair.size(),triple.size())


def physical(t=8):
    # A finite literal version of the third label for a smaller scale.
    # Its degree hypothesis is deliberately not asserted.
    graph=[]
    def fresh():
        graph.append(set())
        return len(graph)-1
    def edge(u,v):
        graph[u].add(v)
        graph[v].add(u)
    def path(u,v,n):
        arc=[u]+[fresh() for _ in range(n-1)]+[v]
        for a,b in zip(arc,arc[1:]):
            edge(a,b)
        return arc
    s,joint,w=fresh(),fresh(),fresh()
    detours=[]
    for start,end in ((s,joint),(w,joint)):
        edge(start,end)
        arc=path(start,end,t)
        for k in range(2,t-1):
            path(arc[k],arc[k+1],2)
        detours.append(arc[1])
    path(*detours,10*t)

    paths=set()
    cycles=set()
    for start in range(len(graph)):
        todo=[(start,1<<start)]
        while todo:
            u,bits=todo.pop()
            if start==s and u==w:
                paths.add(bits.bit_count())
            if bits.bit_count()>=3 and start in graph[u]:
                cycles.add(bits.bit_count())
            for v in graph[u]:
                if v>=start and not bits>>v&1:
                    todo.append((v,bits|(1<<v)))
        reached=set()
        todo=[next(v for v in range(len(graph)) if v!=start)]
        while todo:
            u=todo.pop()
            if u in reached:
                continue
            reached.add(u)
            todo.extend(graph[u]-{start}-reached)
        assert len(reached)==len(graph)-1
    assert all(i&(i-1) for i in cycles)
    assert len(graph[s])==len(graph[w])==2
    assert {u for u in paths if u<10*t}==(
           {3}|set(range(t+2,2*t))|set(range(2*t+1,4*t-4)))
    assert max(paths)<16*t
    assert not any(set(range(a-1,2*a))<=paths for a in range(1,max(paths)+2))
    print('literal relaxation t', t, 'order',len(graph),'extra bivalents',
          sum(len(N)==2 for N in graph)-2,'price count',len(paths),'cycle count',len(cycles))


def signed_cover_boundary():
    stats=[0,0,0]
    empty=0
    for n in (4,5):
        V=tuple(range(n))
        pairs=list(combinations(V,2))
        for bits in range(1<<len(pairs)):
            if bits.bit_count()*2<3*n:
                continue
            edges=[e for i,e in enumerate(pairs) if bits>>i&1]
            if min(sum(v in e for e in edges) for v in V)<3:
                continue
            def conn(del_pair):
                group=set(V)-set(del_pair)
                stack=[group.pop()]
                while stack:
                    v=stack.pop()
                    for e in edges:
                        if v in e:
                            other=e[0]+e[1]-v
                            if other in group:
                                stack.append(other)
                                group.remove(other)
                return not group
            if not all(conn(e) for e in pairs):
                continue
            for edge in edges:
                logical=[p for p in edges if p!=edge]
                cycles=[]
                for z in range(1,1<<len(logical)):
                    ds=[0]*n
                    for i,(a,b) in enumerate(logical):
                        if z>>i&1:
                            ds[a]+=1
                            ds[b]+=1
                    if all(d in (0,2) for d in ds):
                        # On at most five vertices this must be one circuit.
                        cycles.append(z)
                for colour in range(1<<len(logical)):
                    use=0
                    for c in cycles:
                        if not (c&colour).bit_count()%2:
                            use|=c
                    missed=((1<<len(logical))-1)^use
                    assert missed.bit_count()<=2
                    assert all(all(((c&colour).bit_count()&1)==((c>>i)&1)
                                   for c in cycles) for i in range(len(logical)) if missed>>i&1)
                    stats[missed.bit_count()]+=1
    print('signed openings by number of unpaid edges',stats)


if __name__=='__main__':
    core_tests()
    physical()
    signed_cover_boundary()
