"""Finite checks on selected steps of all_expansion_minors.md.
No asymptotic or expander-routing assertion is certified by this program.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

def add(G,x,y,w=1):
    assert x!=y
    G.setdefault(x, {})[y]=w
    G.setdefault(y, {})[x]=w

def path(G,x,y):
    vis=[x]
    pred={x:None}
    for u in vis:
        if u==y:
            r=[]
            while u is not None:
                r.append(u)
                u=pred[u]
            return r[::-1]
        for v in G[u]:
            if v not in pred:
                pred[v]=u
                vis.append(v)
    raise AssertionError("disconnected")

def cost(G,P):
    return sum(G[u][v] for u,v in zip(P,P[1:]))

def median(G,turns):
    cells=[set(path(G,u,v)) for u,v in combinations(turns,2)]
    a=cells[0]&cells[1]&cells[2]
    assert len(a)==1
    return next(iter(a))

def tree_tests(rng,C):
    for _ in range(500):
        n=rng.randrange(4,18)
        G={}
        for y in range(1,n):
            add(G,y,rng.randrange(y),rng.randrange(1,100))
        turns=[rng.randrange(n) for _ in range(3)]
        m=median(G,turns)
        P=[path(G,m,t) for t in turns]
        assert all(set(u)&set(v)=={m} for u,v in combinations(P,2))
        for a,b in product(range(n),repeat=2):
            d=cost(G,path(G,a,b))
            c=cost(G,path(G,a,m))+cost(G,path(G,m,b))
            assert c>=d and (c-d)%2==0
            C["tree_turns"]+=1
        for t in range(n):
            U=[path(G,t,a) for a in turns]
            assert sum(m in u for u in U)>=2
            C["median_visits"]+=1
        sources=rng.sample(range(n),rng.randrange(1,n))
        V=set().union(*(set(path(G,m,s)) for s in sources))
        R=Counter()
        for w in sorted(V-set(sources)-{m}):
            s=next(s for s in sources if w in path(G,m,s))
            R.update(path(G,w,s))
        assert max(R.values(),default=0)<=max(len(path(G,m,s)) for s in sources)
        C["root_routes"]+=1

def mask_tests(C):
    for h in range(3,16):
        for mask in range(1<<h):
            if mask.bit_count()*2<h:
                continue
            occ=[i for i in range(h) if mask>>i&1]
            sums={(x+y)%h for x in occ for y in occ}
            assert all(t%h in sums for t in range(0,2*h,2))
            C["majority_masks"]+=1

def correction_tests(rng,C):
    for _ in range(10000):
        h=rng.randrange(3,300)
        R=rng.randrange(16,150)
        p=1<<rng.randrange(65,71)
        d1=rng.randrange(p//6,p//3)
        d2=rng.randrange(p//6,p//3)
        m=p-d1-d2
        b=m-R**6+rng.randrange(0,R**4)
        if h%2==0 and b%2:
            b+=1
        s=set(rng.sample(range(h),(h+1)//2))
        r=next(r for r in s if (p-b-r)%h in s)
        t=(p-b-r)%h
        u=d1+(r-d1)%h
        v=d2+(t-d2)%h
        diff=p-b-u-v
        assert 0<=diff<=h*R**8 and diff%h==0
        C["fillings"]+=1

def main():
    rng=Random(641231)
    C=Counter()
    tree_tests(rng,C)
    mask_tests(C)
    correction_tests(rng,C)
    # Simultaneous probabilistic reservoir losses.
    assert max(312-200,310-190)+110<240
    assert 190+3<200 and 80<100<190
    assert 5000>300+1700+3 and 5000>100 and 300>100
    assert 99-3>10
    for k,v in sorted(C.items()):
        print(k,v)

if __name__=="__main__":
    main()
