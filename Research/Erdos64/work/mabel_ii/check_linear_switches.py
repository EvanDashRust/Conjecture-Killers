"""Reconstruct witnesses from the linear subset-sum proof, retaining every index."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
from math import gcd
from random import Random

rng=Random(64010)
K=7
cnt=Counter()


def progression(v,D):
    assert len(v)==10*K*D
    cnt["recursive lists"]+=1
    by=defaultdict(list)
    for i,a in enumerate(v):
        assert 1<=a<=D
        by[a].append(i)
    for a,ii in by.items():
        if len(ii)>=K*D:
            cnt["single"]+=1
            return a,0,lambda t:ii[:t]
    d=D//4
    assert d>=1 and K*d>=D
    hot=sorted(range(len(v)),key=v.__getitem__)
    groups=[[] for _ in range(4)]
    for i in hot[:9*K*D]:
        groups[(v[i]-1)//(d+1)].append(i)
    pairs=[]
    for group in groups:
        while len(group)>1 and v[group[0]]<v[group[-1]]:
            pairs.append((group.pop(0),group.pop()))
    assert 2*len(pairs)>=5*K*D
    pairs=pairs[:10*K*d]
    changes=[v[j]-v[i] for i,j in pairs]
    cnt["paired levels"]+=1
    h,x,rec=progression(changes,d)
    assert h<=max(changes)<=v[hot[9*K*D]]
    x+=sum(v[i] for i,j in pairs)
    at=hot[9*K*D:]
    extents=[]
    upper=K*d
    while len(at)>=h:
        # Take one zero sum group from the first h.
        seen={0:0}
        s=0
        for l,i in enumerate(at[:h],1):
            s=(s+v[i])%h
            if s in seen:
                t=seen[s]
                block=at[t:l]
                del at[t:l]
                break
            seen[s]=l
        val=sum(v[i] for i in block)
        assert val%h==0 and len(block)<=val//h<=D<=upper
        extents.append((block,val//h,upper))
        upper+=val//h
        cnt["zero sum batches"]+=1
    assert upper>K*D

    def select(n):
        used=[]
        for block,g,old in reversed(extents):
            if n>old:
                assert n>=g
                n-=g
                used.extend(block)
        assert 0<=n<=K*d
        swap=set(rec(n))
        used.extend(j if z in swap else i for z,(i,j) in enumerate(pairs))
        return used
    return h,x,select


def certify(D,H,pattern):
    v=pattern*(10*K*D//len(pattern)+1)
    v=v[:10*K*D]
    rng.shuffle(v)
    assert all(1<=x<=D and x%H==0 for x in v)
    h,x,lift=progression(v,D)
    assert h%H==0
    reach={0:[]}
    # Each additional list includes two neighbors in units of H. Other
    # offers may change adaptively and no offer need equal the desired H.
    while len(reach)<h//H:
        q=D//H
        u=rng.randint(1,max(1,q-1))
        supply=[H*rng.randint(1,q) for _ in range(3)]+[u*H,min(q,u+1)*H]
        assert gcd(*supply)==H
        c=next(a for a in supply if any((s+a)%h not in reach for s in reach))
        fresh={(s+c)%h:t+[len(v)] for s,t in reach.items()}
        reach.update(fresh)
        v.append(c)
        cnt["adaptive switches"]+=1
    assert len(v)<=(10*K+1)*D
    # Verify each small price by a real set of distinct indices, then sample at scale.
    targets=range(D*h,K*D*h+1,H) if D<=12 else (
        [D*h,K*D*h,D*h+H,K*D*h-H]+[rng.randrange(D*h,K*D*h+1,H) for _ in range(9)])
    for goal in targets:
        extra=reach[goal%h]
        rem=goal-sum(v[i] for i in extra)
        assert rem%h==0 and 0<=rem//h<=K*D
        offered=lift(rem//h)+extra
        assert len(offered)==len(set(offered))
        assert sum(v[i] for i in offered)==goal+x
        cnt["realized totals"]+=1


def exact_toy():
    # Shorter lists show why replacing the linear allowance by a
    # fixed number independent of D cannot work.
    failures=0
    for d in range(2,10):
        for row in combinations_with_replacement(range(1,d+1),d):
            if gcd(*row)!=1:
                continue
            s=1
            for v in row:
                s|=s<<v
            run=s
            for _ in range(d):
                run&=run>>1
            failures+=not run
    assert failures
    print("primitive length-D lists missing D unit steps",failures)


if __name__=="__main__":
    for d in range(1,49):
        for h in range(1,min(6,d)+1):
            palette=list(range(h,d+1,h))
            certify(d,h,palette)
            certify(d,h,[palette[-1]])
            certify(d,h,palette[-min(len(palette),11):])
    for d in [63,65,127,256,512,1023,2048]:
        certify(d,1,list(range(1,d+1)))
        certify(d,2,list(range(2,d+1,2)))
        certify(d,1,list(range(d-13,d+1)))
    print("witnesses",sorted(cnt.items()))
    assert cnt["paired levels"] and cnt["adaptive switches"] and cnt["zero sum batches"]
    exact_toy()
