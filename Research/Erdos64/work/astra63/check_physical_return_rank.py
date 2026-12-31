"""Finite checks for physical_return_rank. No order or power-ban certification."""
from itertools import product
from math import gcd
from random import Random
rng = Random(675)
assert __debug__


def bin_check():
    checks = 0
    for d in range(1, 101):
        for i in range(6*d):
            a = i//d
            # endpoints attain both possible extreme bin differences
            for distance in (2*d, 4*d-1):
                b = (i+distance)//d
                assert (b-a)%6 in (2, 3, 4)
                checks += 1
            # Any shorter-than-d distance has circular residue gap at most 1.
            assert ((i+d-1)//d-a)%6 in (0, 1)
    return checks


# Rooted choices with a genuine unit chain, series, parallel and K4
# (links 0=sa,1=sb,2=ab,3=at,4=bt) as rigid panel.
class Node:
    def __init__(self,depth):
        self.kind = rng.choice("spru" if depth else "u")
        self.children=[]
        self.local=0
        if self.kind == 's':
            k=rng.randrange(2,5)
            self.choices=[tuple(range(k))]
            self.local=rng.randrange(9)==0
        elif self.kind =='p':
            k=rng.randrange(2,4)
            self.choices=[(i,) for i in range(k)]
        elif self.kind=='r':
            k=5
            self.choices=[(0,3),(1,4),(0,2,4),(1,2,3)]
            self.local=rng.randrange(13)==0
        else:
            self.cost=rng.randrange(1,21)
            self.local=self.cost>1 and rng.randrange(11)==0
            self.marks=int(self.local)
            self.mandatory=set()
            self.orig=self.new=()
            self.o_cost=self.n_cost=self.cost
            return
        self.children=[Node(depth-1) for _ in range(k)]
        self.marks=int(self.local)+sum(c.marks for c in self.children)
        self.orig=rng.choice(self.choices)
        self.o_cost=sum(self.children[i].o_cost for i in self.orig)
        self.mandatory={i for i in self.orig if self.children[i].marks}

    def calculate(self,old):
        self.old=old
        idx={id(c) for c in self.children if c.marks}
        if self.kind=='u':return
        for i,c in enumerate(self.children):
            c.calculate(old and i in self.orig)
        allowed=self.choices
        if self.marks and old:
            if self.kind=='p':allowed=[self.orig]
            else: allowed=[st for st in allowed if self.mandatory<=set(st)]
        if self.marks and not old and len(idx)==1 and self.kind!='s':
            allowed=[st for st in allowed if not any(id(self.children[i]) in idx for i in st)]
        cost=lambda choice:sum(self.children[i].n_cost for i in choice)
        self.new=max(allowed,key=cost)
        self.n_cost=cost(self.new)
        if old:
            assert self.n_cost>=self.o_cost

    def audit(self,visited):
        if self.old and self.marks:
            assert visited
            if self.kind=='p': assert self.orig==self.new
            if self.kind=='r': assert self.mandatory<=set(self.new)
        if visited and self.marks and not self.old:
            if self.kind not in 'su' and len([c for c in self.children if c.marks])==1:
                assert all(not self.children[i].marks for i in self.new)
        return int(self.marks and visited and not self.old and self.kind!='u')+sum(
            c.audit(visited and i in self.new) for i,c in enumerate(self.children))


def k4():
    # Force the f=ab term at every conditioned maximum, test the unary residue.
    count = 0
    for g in range(3,14):
        for a,b,c,d in product(range(1,(g+1)//2),repeat=4):
            for f in (g,2*g,g//2):
                if not f:continue
                costs=(a+c,b+d,a+f+d,b+f+c)
                if len({w%g for w in costs})==1:
                    assert f%g==0
                    count+=1
    return count


def images():
    count=0
    for K in range(6,70):
        U=2**(4*K).bit_length()
        pows=[1<<i for i in range(K.bit_length())]
        for p,q in product(pows,repeat=2):
            A={p,U-p}
            for b in (q,U-q):
                for x in A:
                    j=x-b
                    if j<=0:continue
                    C={j+q,j+U-q}
                    assert len(A&C)<=1
                    assert j+p+q in (U,2*max(p,q))
                    assert j+p+q>=4 and not (j+p+q)&(j+p+q-1)
                    count+=1
    return count


def lost_meter():
    # Powers 10^-6 and 10^-5 in the text. Strict gaps do not depend on m/n.
    for a in (1e-8,1e-11,1e-14):
        for c in (1e-2,1e-5,1e-8):
            L=a*c/20
            K=L*c/4
            assert 3*a+1e-6<1e-5
            assert 8*a<1e-6
            assert L<a*c/2 and K<c*L
    assert 1.5*(1-128/100000)>1.49


if __name__=="__main__":
    print("bin extrema",bin_check())
    sums=[0,0]
    for _ in range(2000):
        root=Node(5)
        root.calculate(True)
        off=root.audit(True)
        sums[0]+=root.marks
        sums[1]+=off
        assert off<=5*root.marks
    print("selected route choices",2000,"total marks, off-original dirty",sums)
    print("small-arm K4 residue tests",k4())
    print("colliding image pairs",images())
    lost_meter()
    print("OK. No asymptotic comparison or geometric proof by computation.")
