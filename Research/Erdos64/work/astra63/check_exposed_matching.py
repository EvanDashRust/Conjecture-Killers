"""Finite controls of exposure, rank alignment, interpolation allocations."""
from collections import Counter
from itertools import combinations, permutations
from math import log2
from random import Random

rng=Random(63518)
hits=Counter()


def swaps(p):
    m=len(p)
    X=list(range(m))
    Y=list(range(m,2*m))
    delta=0
    records=[]
    for i,j in combinations(X,2):
        if p[i]<=p[j]:
            continue
        path1=X[:i+1]+Y[p[i]:]
        path2=Y[:p[j]+1]+X[j:]
        assert len(path1+path2)==len(set(path1+path2))
        drops={t for t in X if ((t in path1 or t in path2) !=
             (m+p[t] in path1 or m+p[t] in path2))}
        exact={t for t in X if ((i<t<j) != (p[j]<p[t]<p[i]))}
        assert drops==exact
        assert abs(i+p[i]-j-p[j])<=len(drops)
        delta=max(delta,len(drops))
        records.append((i,j))
        hits["swaps"]+=1
    for i,j in records:
        c=i+p[i]
        for t in X:
            if i<=t<=j or p[j]<=p[t]<=p[i]:
                assert abs(t+p[t]-c)<=2*delta
        hits["reversal_intervals"]+=1
    hits["permutations"]+=1


def falling_guards(m):
    p=list(range(m-1,-1,-1))
    left=m//10
    mid=2*m//5
    later=4*m//5
    for pivot,k in [(mid,0),(later,1),(m//5,2)]:
        active_X=list(range(pivot+1))
        active_Y=list(range(p[pivot]+1))
        assert left in active_X and p[left] not in active_Y
        if k==1:
            assert mid in active_X
        if k==2:
            assert p[mid] in active_Y
        hits["reversal_reserves"]+=1


def ranked_counts(xs,ys,q):
    n=max(xs)+1
    cells=Counter((q*x//n,y) for x,y in zip(xs,ys))
    labels=Counter(ys)
    peaks={}
    for (i,y),count in cells.items():
        peaks[y]=max(peaks.get(y,0),count)
    entropy=sum(c*log2(labels[y]/c) for (i,y),c in cells.items())/len(xs)
    assert entropy+1e-10>=log2(len(xs)/sum(peaks.values()))
    return entropy


def check_entropy():
    L=8
    for _ in range(600):
        n=rng.randrange(20,500)
        k=rng.randrange(2,10)
        h=rng.randrange(1,1+n//2)
        ys=[rng.randrange(h) for i in range(n)]
        lo=ranked_counts(range(n),ys,k)
        hi=ranked_counts(range(n),ys,k*L)
        groups={}
        for x,y in enumerate(ys):
            groups.setdefault((x*k//n,y),[]).append(x*(k*L)//n)
        chosen=0
        for q in groups.values():
            ss=sorted(set(q))[1:-2]
            chosen+=sum(t in ss for t in q)
        assert hi-lo<=1+log2(3)+chosen*log2(L)/n+1e-8
        hits["entropy_fibers"]+=len(groups)


def held_tests():
    for _ in range(4000):
        n=rng.randrange(5,70)
        a,x,b,z=sorted(rng.sample(range(1,n),4))
        g,p=rng.randint(1,400),rng.randint(1,400)
        first=x+p+n-z
        other=a+g+b-x+p+n-z
        assert first-other==2*x-a-b-g
        walk=list(range(a+1))+list(range(b,x-1,-1))+list(range(z,n+1))
        assert len(walk)==len(set(walk))
        hits["reverse_guard_paths"]+=1


def tripods():
    for _ in range(4500):
        x=sorted(rng.sample(range(500),6))
        y=rng.sample(range(500),6)
        p=[rng.randint(1,200) for t in x]
        def changed(i,j):
            return p[i]+p[j]+abs(y[j]-y[i]) != abs(x[j]-x[i])
        assert any(all(changed(i,j) for i,j in combinations(t,2))
                   for t in combinations(range(6),3))
        hits["six_leaf_trees"]+=1


if __name__=="__main__":
    for n in range(2,9):
        for p in permutations(range(n)):
            swaps(p)
    for n in range(40,500):
        falling_guards(n)
    check_entropy()
    held_tests()
    tripods()
    for key in sorted(hits):
        print(key,hits[key])
