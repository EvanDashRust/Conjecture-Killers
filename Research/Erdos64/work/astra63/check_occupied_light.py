"""Finite checks of the repeated-label correction and ownership counts."""
from itertools import product
from random import Random
from collections import Counter, defaultdict

def intervals(word):
    rem=list(enumerate(word))
    chosen=[]
    while rem:
        locations={}
        found=False
        for p,(i,a) in enumerate(rem):
            if a in locations:
                found=True
                chosen.append((locations[a],i,a))
                rem=[(j,b) for j,b in rem[p+1:] if b!=a]
                break
            locations[a]=i
        if not found:
            break
    return chosen

def words():
    count=0
    for n in range(2,11):
        for w in product(range(3),repeat=n):
            c=Counter(w);M=max(c.values());q=len(c)
            a=intervals(w)
            assert len({i for _,_,i in a})==len(a)
            assert all(w[x]==w[y]==i for x,y,i in a)
            assert all(p[1]<r[0] for p,r in zip(a,a[1:]))
            assert len(a)*(M+q+1)+q>=n
            count+=1
    return count

def correction(rng):
    n=0
    for w in range(2,72,2):
        for _ in range(125):
            classes=defaultdict(list)
            for i in range(4*w):
                s=rng.randrange(-50,60)
                step=rng.randrange(1,3)
                classes[s%2,step].append(s)
            (phase,step),a=max(classes.items(),key=lambda kv:len(kv[1]))
            assert len(a)>=w
            shift=sum(a[:w])
            residues={(shift+step*j)%w for j in range(w+1)}
            assert set(range(0,w,2))<=residues
            n+=1
    return n

def peeling(rng):
    n=0
    # Labeled bipartite records of multiplicity one.
    for _ in range(3500):
        r=24
        labels=[rng.randrange(4) for _ in range(r*r)]
        edges=[((i,a),(j+r,a)) for i in range(r) for j in range(r)
               if rng.randrange(2)==0 for a in [labels[i*r+j]]]
        d=Counter(u for e in edges for u in e)
        cutoff=rng.randrange(1,18)
        live=[e for e in edges if min(d[u] for u in e)>cutoff]
        paid=len(edges)-len(live)
        while True:
            q=Counter(u for e in live for u in e)
            small={u for u in q if 5*q[u]<cutoff}
            if not small:break
            live=[e for e in live if all(v not in small for v in e)]
        assert len(edges)-len(live)<=2*paid
        counts=Counter(e[0][1] for e in live)
        assert all(25*s>=cutoff**2 for s in counts.values())
        n+=1
    return n

def owned(rng):
    count=0
    for _ in range(3000):
        n=rng.randrange(4,30)
        h=rng.randrange(2,n)
        k=rng.randrange(1,5)
        to_labels=[set(rng.sample(range(h),rng.randrange(min(k,h)+1))) for i in range(n)]
        to_bins=[set(rng.sample(range(n),rng.randrange(min(k,n)+1))) for u in range(h)]
        paid=set()
        for a in range(h):
            for i in to_bins[a]:
                for j in range(n):
                    if a in to_labels[j] or j in to_bins[a]:
                        paid.add(tuple(sorted((i,j))))
        assert len(paid)<=(n+h)*k*k
        count+=1
    return count

if __name__=="__main__":
    rng=Random(3047273)
    print("words checked:",words())
    print("even baseline corrections:",correction(rng))
    print("deletion and label counts:",peeling(rng))
    print("bounded owner orientation tests:",owned(rng))
