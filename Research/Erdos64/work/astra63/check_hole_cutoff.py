"""Independent controls for signed-charge helpers. No tested regional B."""
from itertools import combinations,product
from collections import Counter
from random import Random


def isum(A,B):
    return {a+b for a in A for b in B}


def masks(w,g):
    both=(1<<(w+1))-1
    for bits in range(1<<(w+1)):
        if not bits&1 or not bits>>w:
            continue
        if any((bits>>i)&((1<<(g+1))-1)==0 for i in range(w+1-g)):
            continue
        yield {i for i in range(w+1) if bits>>i&1}


def sparse_holes():
    good=[]
    for w in range(6,12):
        for A in masks(w,1):
            H=set(range(w+1))-A
            if any(b-a<=2 for a,b in combinations(sorted(H),2)):
                continue
            assert set(range(1,w+1))<=isum(A,{0,1})
            assert set(range(2,w+1))<=isum(A,{0,2})
            good.append(A)
    count=0
    for A,B in product(good,repeat=2):
        assert set(range(2,max(A)+max(B)-1))<=isum(A,B)
        count+=1
    print('spaced-hole lists',len(good),'ordered pairs',count)
    counts=Counter()
    for g in (1,2,3):
        menu=[]
        for w in range(max(g,3),12):
            for A in masks(w,g):
                if not set(range(g+1))<=A or not set(range(w-g,w+1))<=A:
                    continue
                menu.append(A)
        for A,B in product(menu,repeat=2):
            assert set(range(max(A)+max(B)+1))==isum(A,B)
            counts[g]+=1
    print('ordered full pair tests by fringe width',dict(counts))


def residual():
    rng=Random(7971)
    stats=Counter()
    for _ in range(10000):
        n=rng.randint(2,9)
        w=rng.randint(1,n-1)
        D=set(range(n))
        def subset(pool,p=.4):
            return {v for v in pool if rng.random()<p}
        incoming=[set(range(i,i+w+1)) for i in range(n-w)]
        incoming.extend(({0},{n-1}))
        T=subset(range(-3,5))
        C=subset(range(n),.2)
        F=subset(D,.3)
        targets=[[subset(range(-3,n+5),.2) for _ in range(rng.randint(1,3))]
                 for _ in range(rng.randint(1,3))]
        # Existence of an admissible V defeating every candidate state.
        by_hand=False
        for V in masks(n-1,w):
            if V & F:
                continue
            output=C|isum(V,T)
            if all(any(not W&output for W in alt) for alt in targets):
                by_hand=True
                break
        via_max=False
        for ws in product(*targets):
            W=set().union(*ws)
            if C&W:
                continue
            avail=D-F-{x-t for x in W for t in T}
            if all(avail&Q for Q in incoming):
                via_max=True
                break
        assert by_hand==via_max
        stats['mask obstructions' if via_max else 'covered']+=1
    print('order of quantifiers',dict(stats))


def is_connected(adj,delset):
    vs=set(adj)-set(delset)
    wait=[vs.pop()]
    while wait:
        x=wait.pop()
        new=vs&adj[x]
        vs-=new
        wait.extend(new)
    return not vs


def test_opening():
    stats=Counter()
    for n in (4,5,6):
        V=range(n)
        pairs=list(combinations(V,2))
        for bits in range(1<<len(pairs)):
            if 2*bits.bit_count()<3*n:
                continue
            E=[p for i,p in enumerate(pairs) if bits>>i&1]
            R={i:set() for i in V}
            for i,j in E:
                R[i].add(j)
                R[j].add(i)
            if min(map(len,R.values()))<3 or not all(is_connected(R,p) for p in pairs):
                continue
            for s,t in E:
                if len(R[s])!=3 or len(R[t])!=3:
                    continue
                for x,y in E:
                    if (x,y)==(s,t):
                        continue
                    adj={i:row.copy() for i,row in R.items()}
                    for i,j in ((x,y),(s,t)):
                        adj[i].remove(j)
                        adj[j].remove(i)
                    if any(len(adj[a]&adj[b])>=2 for a,b in pairs):
                        continue
                    lengths=set()
                    stack=[(x,1<<x)]
                    while stack:
                        u,seen=stack.pop()
                        if u==y:
                            lengths.add(seen.bit_count()-1)
                            continue
                        for v in adj[u]:
                            if not seen>>v&1:
                                stack.append((v,seen | (1<<v)))
                    gap=min(abs(p-q) for p,q in combinations(lengths,2))
                    assert gap<=2
                    stats[gap]+=1
    # Heawood supplies square-free, bipartite remnants where step one
    # is genuinely unavailable. No C8 exclusion is asserted here.
    R={i:set() for i in range(14)}
    E=[(i,7+(i+k)%7) for i in range(7) for k in (0,1,3)]
    for i,j in E:
        R[i].add(j)
        R[j].add(i)
    assert all(is_connected(R,p) for p in combinations(R,2))
    assert all(len(R[x]&R[y])<=1 for x,y in combinations(R,2))
    for (s,t),(x,y) in product(E,repeat=2):
        if (s,t)==(x,y):
            continue
        adj={i:row.copy() for i,row in R.items()}
        for i,j in ((s,t),(x,y)):
            adj[i].remove(j)
            adj[j].remove(i)
        lengths=set()
        stack=[(x,1<<x)]
        while stack:
            q,seen=stack.pop()
            if q==y:
                lengths.add(seen.bit_count()-1)
            else:
                stack.extend((v,seen|(1<<v)) for v in adj[q] if not seen>>v&1)
        gap=min(abs(p-q) for p,q in combinations(lengths,2))
        assert gap==2
        stats[gap]+=1
    print('literal marked openings by smallest step',dict(stats))


def packets():
    rng=Random(55183)
    stats=Counter()
    for _ in range(2000):
        p1,p2 = rng.randrange(5),rng.randrange(5)
        P=rng.randint(1,10)
        data=[rng.randint(2,19) for i in range(p1)]+[rng.randint(4,19) for i in range(p2)]
        k=p1+2*p2
        z=rng.randrange(k+2) if k else 0
        out={1-z}
        for x in data:
            out=isum(out,range(x,2*x+P+1))
        A=sum(data)
        assert out==set(range(1-z+A,2-z+2*A+P*(p1+p2)))
        assert min(out)>=1
        stats['word']+=1
    print('interval aggregation over counted words',stats['word'])


if __name__=='__main__':
    sparse_holes()
    residual()
    test_opening()
    packets()
