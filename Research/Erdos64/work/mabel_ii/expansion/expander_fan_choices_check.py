"""Finite arithmetic and scale controls for the terminal menu argument."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from math import log

import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np


def growth():
    rng=Random(813907)
    checks=0
    thinning=0
    for s in range(5,50):
        for _ in range(32):
            labels=range(12)
            old=rng.sample(range(s),rng.randrange(1,s+1))
            used={x:set(rng.sample(labels,rng.randrange(4))) for x in old}
            menu={v:set(rng.sample(labels,rng.randint(1,10))) for v in range(s)
                  if rng.randrange(3)}
            heavy={y for y in labels if 4*sum(y in used[x] for x in old)>len(old)}
            V={v for v in menu if menu[v]-heavy}
            T=set(old)
            T.update((x+v)%s for x,v in product(old,menu) if menu[v]-used[x])
            diffs={(u-v)%s for u,v in product(V,V)}
            for d in diffs:
                assert 2*sum((t+d)%s in T for t in T)>=len(old)
                checks+=1
            assert 2*len(T)**2>=len(diffs)*len(old)
            pruned={v:set(sorted(L)[:3]) for v,L in menu.items()}
            for x,y in combinations(labels,2):
                removed={x,y}
                assert {v for v in menu if menu[v]-removed}=={
                        v for v in pruned if pruned[v]-removed}
                thinning+=1
    print("translate intersections and thinnings",checks,thinning)


def triples():
    rng=Random(517914)
    all_triples=0
    for s in (61,129,161):
        sets=[rng.sample(range(s),s-s//10) for _ in range(3)]
        k=2
        assigned=[]
        excluded=set()
        for S in sets:
            R={v:set(rng.sample(sorted(set(range(2*s))-excluded),k)) for v in S}
            assigned.append(R)
            excluded.update(u for u in range(2*s)
                            if sum(u in L for L in R.values())*20*k>s)
        A,B,C=assigned
        count=[0]*s
        good=[0]*s
        for x,y,z in product(A,B,C):
            target=(x+y+z)%s
            count[target]+=1
            if not (A[x]&B[y] or A[x]&C[z] or B[y]&C[z]):
                good[target]+=1
        assert all(b*10>=7*s*s and (b-g)*20<=3*s*s for b,g in zip(count,good))
        all_triples+=sum(good)
    print("all targets and disjoint triples",sum((61,129,161)),all_triples)


def mixing():
    rng=np.random.default_rng(516162)
    for h in (100,200,5000):
        for kind in range(2):
            v=rng.normal(size=(h,8))
            if kind:
                v[0]*=h
            v-=v.mean(axis=0)
            v/=np.linalg.norm(v)
            energies=(v*v).sum(axis=1)
            heavy=energies>16/h
            if energies[heavy].sum()>=.5:
                a=sorted(energies[heavy],reverse=True)
                assert max((j+1)*x for j,x in enumerate(a))>=1/(2*(1+log(h)))
                assert all((x**.5-(2/h)**.5)**2>x/4 for x in a)
            else:
                a=v[~heavy,:]
                a-=a.mean(axis=0)
                assert (a*a).sum()>1/3
                a/=np.linalg.norm(a)
                assert (a*a).sum(axis=1).max()<=120/len(a)
    for i in range(1,250):
        xi=F(i,1000)
        r=F(1,2)-xi/2
        s=xi/100
        M0=1-7*xi/8
        assert max(s+r,2*r)<M0 and 2*s+r<M0
    print("mixing and alternative budgets ok")


if __name__=="__main__":
    growth()
    triples()
    mixing()
