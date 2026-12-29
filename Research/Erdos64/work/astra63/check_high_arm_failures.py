"""Finite tests of coordinate, matching and selection computations."""
from itertools import permutations
from random import Random
from collections import Counter
rng=Random(64)
totals=Counter()

# Verify the ordered traversal on every permutation through eight rungs.
for n in range(2,9):
    for perm in permutations(range(n)):
        best=[]
        for sign in [1,-1]:
            prefixes=[]
            for i,y in enumerate(perm):
                previous=max((prefixes[j] for j in range(i)
                              if sign*(y-perm[j])>0),key=len,default=[])
                chain=previous+[i]
                prefixes.append(chain)
                if len(chain)>len(best):best=chain
        assert len(best)**2>=n
        if len(best)%2:best.pop()
        assert len(best)>=2
        path=[]
        x=0
        for i,j in zip(best[::2],best[1::2]):
            step=1 if perm[i]<perm[j] else -1
            path.extend(('A',z) for z in range(x,i+1))
            path.extend(('B',z) for z in range(perm[i],perm[j]+step,step))
            x=j
        path.extend(('A',z) for z in range(x,n))
        assert len(path)==len(set(path))
        assert path[0]==('A',0) and path[-1]==('A',n-1)
        assert sum(x[0]!=y[0] for x,y in zip(path,path[1:]))==len(best)
        totals['ordered traversals']+=1

# Monotone nearby-reference controls. Coordinates may have repeated targets.
for case in range(200):
    t=rng.randrange(3,20)
    guides=[(i*t,i//2*t) for i in range(1,20)]
    for y in range(1,10*t,t//2):
        less=[x for x,b in guides if b<y]
        greater=[x for x,b in guides if b>y]
        centers=([max(less)] if less else [])+([min(greater)] if greater else [])
        centers+=[x for x,b in guides if b==y]
        assert len(centers)<=4
        for x in range(t,19*t):
            cost=max([1]+[abs(x-r)+abs(y-b)-t for r,b in guides if (x-r)*(y-b)<0])
            assert min(abs(x-r) for r in centers)<=t+cost
            totals['bounded-center checks']+=1

# Rank overlap and repeated-label accounting. Sparse groups are sampled
# at several dyadic scales with both types of obstruction present.
for case in range(200):
    eps=1/8
    t=rng.randrange(1,5)
    seen=set()
    cand=[]
    for z in range(10):
        for k in range(6,11):
            D=2**k
            size=rng.randrange(2,int(eps*D))
            base=rng.randrange(5000)
            local=[x for x in range(base,base+int(eps*D)) if x not in seen]
            if len(local)<2:continue
            starts=rng.sample(local,min(len(local),size))
            seen.update(starts)
            for i,x in enumerate(starts):
                y=starts[i-1]
                cand.append((D,z,x,min(x,y),max(x,y)))
    chosen=[]
    for D,z,x,l,r in sorted(cand,reverse=True):
        for e in chosen:
            H,w,a,b,charges=e
            if r+t>=a and l-t<=b:
                charges[0]+=1
                break
            if z==w:
                charges[1]+=1
                break
        else:
            chosen.append((D,z,l,r,[1,0]))
    assert len(chosen)==len({e[1] for e in chosen})
    assert sum(sum(e[4]) for e in chosen)==len(cand)
    for D,z,l,r,charges in chosen:
        assert charges[0]<=3*eps*D+2*t+1
        assert charges[1]<=2*eps*D
        totals['sparse rank obstructions']+=charges[0]
        totals['sparse label obstructions']+=charges[1]

# Vitali enlargement on a line, with unit-spaced integer positions.
for case in range(500):
    circles=[(2**rng.randrange(1,10),rng.randrange(10000)) for _ in range(300)]
    kept=[]
    for D,q in sorted(circles,reverse=True):
        for E,k in kept:
            if abs(k-q)<=D+E:
                assert abs(k-q)+D<=3*E
                totals['dense enlargements']+=1
                break
        else:
            kept.append((D,q))
for k,v in sorted(totals.items()):print(k,v)
