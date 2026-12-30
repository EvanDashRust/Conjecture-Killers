"""Finite controls for shared_boundary.md. No graph conditions are inferred by sampling."""
from random import Random
from itertools import product
from check_short_optimum import packing


def tree_test():
    rng=Random(645253)
    total=0
    for n in range(3,120):
        for _ in range(50):
            nbr=[[] for j in range(n)]
            cuts=set()
            for i in range(1,n):
                j=rng.randrange(i)
                nbr[j].append(i)
                nbr[i].append(j)
                if j not in cuts:cuts.add(i)
            blocks=set(range(n))-cuts
            for v in list(cuts):
                if len(nbr[v])==1:
                    # Add a leaf block so every cut vertex is internal.
                    blocks.add(len(nbr))
                    nbr[v].append(len(nbr))
                    nbr.append([v])
            mark=[int(v in blocks and len(nbr[v])==1)+rng.randrange(2)
                  if v in blocks else rng.randrange(2) for v in range(len(nbr))]
            h=sum(mark)
            d=[len(s)+k for s,k in zip(nbr,mark)]
            assert sum(t for t in d if t>=3)<=3*h
            selected=[]
            for j in blocks:
                hit=mark[j] or any(mark[v] for v in nbr[j])
                if d[j]>=3 or hit:selected.append(j)
                else:assert d[j]==2
            assert sum(1+d[j] for j in selected)<=12*h
            total+=1
    print('block trees',total)


def exchanges():
    rng=Random(645254)
    n=joint=0
    for _ in range(1500):
        s=28
        bank=[sum(1<<j for j in rng.sample(range(s),rng.randint(3,8)))
              for _ in range(rng.randint(4,16))]
        opt=packing(bank)
        h=rng.randint(1,6)
        H=sum(1<<j for j in rng.sample(range(s),h))
        # Make an arbitrary union of components off H via saturation.
        U=rng.getrandbits(s)&~H
        while True:
            old=U
            for m in bank:
                if m & H==0 and m & U:U |= m
            if U==old:break
        new=packing([m for m in bank if m&~U==0])
        u=sum(1 for a in opt if a&~U==0 and a.bit_count()<=4)
        k=sum(1 for a in opt if a&~U==0 and a.bit_count()>4)
        ell=sum(1 for a in opt if a&H and a&U)
        keep=[a for a in opt if a&U==0]
        assert len(keep)+k+u+ell==len(opt)
        assert len(new)+len(keep)<=len(opt)
        assert len(new)<=k+u+ell and ell<=h
        n+=1
        joint+=int(ell>=2)
    print('joint exchanges',n,'multiple crossings',joint)


def transfer():
    n=m=0
    for K in [1,4,17,64,4096]:
        for h,u,k in product(range(1,33),range(24),range(32)):
            if 4*k*(K+1)>h+K*(k+h+u):continue
            assert 3*k<=h+u and 3*(k+h+u)<=4*(h+u)
            n+=1
    # alpha = v/w in the flow comparison.
    for v,w in product(range(1,10),range(2,52)):
        d=w//(2*v)
        if not d:continue
        for f,e,r in product(range(32),range(8),range(17)):
            if r*w>e*w+v*f:continue
            assert f>=d*(r-e)
            m+=1
    print('length payments',n,'quota cuts',m)


if __name__=='__main__':
    tree_test()
    exchanges()
    transfer()
