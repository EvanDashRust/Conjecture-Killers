"""Exhaust the cyclic doubling test and both integer lifts."""
from itertools import product
from collections import Counter

cnt=Counter()


def exact(n):
    full=(1<<n)-1
    halflist=[0]*(1<<n)
    # For a subset X of residues, record all preimages under doubling.
    for mask in range(1,1<<n):
        lo=mask&-mask
        j=lo.bit_length()-1
        add=(1<<(j//2))|(1<<(j//2+n//2)) if j%2==0 else 0
        halflist[mask]=halflist[mask-lo]|add
    def mids(mask):
        sums=0
        b=mask
        while b:
            bit=b&-b
            b-=bit
            j=bit.bit_length()-1
            sums|=((mask<<j)|(mask>>(n-j)))&full
        return halflist[sums]
    for mask in range(1<<n):
        m=mask
        for r in range(1,n.bit_length()):
            m=mids(m)
            lb=min(n,mask.bit_count()<<r)
            assert m.bit_count()>=lb
            if mask&(mask+1)==0:
                assert m.bit_count()==lb
                cnt["interval equalities"]+=1
            cnt["iterated images"]+=1
        cnt["cyclic subsets"]+=1


def products():
    # C2 x C4 and C4 x C4, with large doubling kernel.
    for a,b in ((2,4),(4,4)):
        group=list(product(range(a),range(b)))
        def add(x,y):
            return (x[0]+y[0])%a,(x[1]+y[1])%b
        lifts=[sum(1<<k for k,z in enumerate(group) if add(z,z)==w) for w in group]
        table=[[lifts[group.index(add(x,y))] for y in group] for x in group]
        for mask in range(1<<len(group)):
            rows=[i for i in range(len(group)) if mask>>i&1]
            out=0
            for i in rows:
                for j in rows:
                    out|=table[i][j]
            assert out.bit_count()>=min(len(group),2*len(rows))
            cnt["product subsets"]+=1


def transfer():
    for d in (8,16,32,64,128):
        for j in [0,1,2,3,4,7,8,13]:
            for x,y in product(range(j+2,d-j-2),repeat=2):
                lifts={i for i in range(d) if (2*i-x-y)%d==0}
                if (x+y)%2:
                    assert not lifts
                    continue
                mid=(x+y)//2
                early=[mid-k for k in (d,d//2) if -d//2<=mid-k<0]
                assert len(early)==1
                z=early[0]
                assert z<min(x-j,y-j)
                assert lifts=={z%d,(z+d//2)%d}
                assert x+y-2*z in (d,2*d)
                cnt["two-lift pairs"]+=1
    # Without a second shift the density conclusion is false on the line.
    d=32
    z=(4+6)//2
    assert not -d//2<=z-d<0
    assert -d//2<=z-d//2<0
    # Odd cyclic factors invalidate doubling.
    g=12
    a={0,3,6,9}
    out={z for z in range(g) if (2*z)%g in {(i+j)%g for i in a for j in a}}
    assert out==a
    cnt["negative controls"]+=2


if __name__=="__main__":
    for k in range(1,5):
        exact(1<<k)
    products()
    transfer()
    for x,y in sorted(cnt.items()):
        print(x,y)
