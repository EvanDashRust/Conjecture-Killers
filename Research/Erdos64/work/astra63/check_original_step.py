"""Exhaustive signed representations on short lists and explicit recentering."""
from itertools import combinations_with_replacement, product
from functools import lru_cache
from collections import Counter
from random import Random
C=Counter()


def lift(A,d,R):
    used=0
    change=0
    negative=0
    for pos,neg in R:
        assert pos & neg==0 and not used & (pos|neg)
        used|=pos|neg
        inc=sum(v for i,v in enumerate(A) if pos>>i&1)
        dec=sum(v for i,v in enumerate(A) if neg>>i&1)
        assert inc-dec==d
        negative+=dec
        change+=d
        C["representations"]+=1
    if len(R)<10:
        for state in product((0,1),repeat=len(R)):
            mask=sum(p if bit else n for bit,(p,n) in zip(state,R))
            got=sum(v for i,v in enumerate(A) if mask>>i&1)
            assert got==negative+d*sum(state)
            C["arithmetic_lifts"]+=1
    assert negative+change<=sum(A)


def check(A):
    L=(sum(A)+1).bit_length()
    table={d:{} for d in A}
    for word in product((-1,0,1),repeat=len(A)):
        if sum(abs(x) for x in word)>L:
            continue
        d=sum(x*y for x,y in zip(A,word))
        if d in table:
            p=sum(1<<i for i,a in enumerate(word) if a>0)
            n=sum(1<<i for i,a in enumerate(word) if a<0)
            table[d][p|n]=(p,n)
    cap={}
    for d,rows in table.items():
        @lru_cache(None)
        def best(mask):
            if not mask:
                return []
            t=mask & -mask
            opts=[best(mask^t)]+[[pair]+best(mask^a) for a,pair in rows.items()
                                 if t&a and (a&mask)==a]
            return max(opts,key=len)
        result=best((1<<len(A))-1)
        cap[d]=len(result)
        lift(A,d,result)
    for B in range(1,len(A)+2):
        assert sum(cap[d]<B for d in A)<L*L*B
        used=0
        seen=[]
        for i,d in enumerate(A):
            if cap[d]>=B or used>>i&1:
                continue
            used|=1<<i
            seen.append(d)
            for a in table[d]:
                if not used&a:
                    used|=a
        assert len(seen)<L
        vals={0}
        for d in seen:
            vals|={v+d for v in vals}
        assert len(vals)==1<<len(seen)
        C["pivot_lists"]+=1
    C["inputs"]+=1


for k in range(1,8):
    for A in combinations_with_replacement(range(1,5),k):
        check(A)

# Large distinct inputs with explicit non-singleton representations of an original pivot.
R=Random(49011)
for k in range(30,230,5):
    d=10**7
    A=[d]
    reps=[(1,0)]
    for j in range(k):
        x,y=R.randrange(1,d//3),R.randrange(1,d//3)
        i=len(A)
        A.extend([d+x,d+y,d+x+y])
        reps.append((3<<i,4<<i))
    lift(A,d,reps)
    C["large_banks"]+=1
for k,v in sorted(C.items()):
    print(k,v)
