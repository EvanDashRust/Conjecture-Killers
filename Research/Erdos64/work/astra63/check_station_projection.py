"""Local controls for station_projection.md. Python 3 with assertions."""
from itertools import permutations,combinations
from math import gcd
from random import Random

def correction():
    checked=0
    for p in range(1,161):
        q=p//(p&-p)
        r=1
        while (2**r-1)%q:r+=1
        for b in range(8):
            c=2**b
            if c%(p&-p):continue
            targets=[2**k for k in range(12,12+r) if (2**k-2*c)%(2*p)==0]
            assert len(targets)==1
            P=targets[0]
            for W in range(2,84,2):
                options={(2*c+2*p*j)%W for j in range(W)}
                assert len(options)*gcd(2*p,W)==W
                assert P%W in options
                checked+=1
    print("periods, end offers and extension moduli",checked)

def turns():
    rng=Random(64152)
    plus=minus=tested=0
    for p in range(1,31):
        for order in permutations(range(5)):
            X=[2*p*x+1 for x in sorted(rng.sample(range(120),5))]
            Y=sorted(2*p*x for x in rng.sample(range(120),5))
            g={(i,j):2*p+abs(Y[order[i]]-Y[order[j]])-(X[j]-X[i])
               for i,j in combinations(range(5),2)}
            assert gcd(*g.values())==2*p
            assert any(g[i,j]+g[j,k]-g[i,k]==2*p
                       for i,j,k in combinations(range(5),3))
            plus+=int(max(g.values())>0)
            minus+=int(min(g.values())<0)
            tested+=1
    print("permuted blocks, positive and negative directions",tested,plus,minus)

def cells():
    count=0
    for p in range(1,34):
        for sign in (-1,1):
            for e in [2*p+2,1024,2048]:
                P=2**16
                for x,y in [(0,0),(0,e-1),(e-1,0),(e-1,e-1)]:
                    gap=P-sign*2*e+y-x
                    assert e<sign*(P-gap)<3*e
                    count+=1
    print("cell endpoints",count)
if __name__=="__main__":
    assert __debug__
    correction()
    turns()
    cells()
