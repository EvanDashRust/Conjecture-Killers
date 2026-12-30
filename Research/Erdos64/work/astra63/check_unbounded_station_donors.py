"""Finite controls of modular correction and the two-turn sweep."""
from collections import Counter
from math import gcd
from random import Random

def light(rng):
    n=0
    for p in range(1,21):
        for W in range(2,41,2):
            for _ in range(7):
                d0=gcd(2*p,W)
                g=2 if (p%2 and rng.randrange(2)) else 1
                A=2*rng.randrange(1,200)
                choices={A%W}
                for j in range(d0):
                    opts=[p]
                    while gcd(2*p,*[q-p for q in opts])!=g:
                        opts.append(2*rng.randrange(15)+1 if g==2 else rng.randrange(1,31))
                    choices={(u+p+q)%W for u in choices for q in opts}
                reachable={(u+2*p*j)%W for j in range(W) for u in choices}
                assert all(i in reachable for i in range(0,W,2))
                n+=1
    return n

def sweep(rng):
    n=0
    for _ in range(6000):
        p=rng.randrange(1,16)
        x=[rng.randrange(2*p)]
        y=[rng.randrange(2*p)]
        for k in range(55):
            x.append(x[-1]+2*p*rng.randrange(1,11))
            y.append(y[-1]+2*p*rng.randrange(1,11))
        l,i,j,r=sorted(rng.sample(range(56),4))
        a,b=[rng.randrange(1,2000) for _ in range(2)]
        tau=0
        def run(x,y,a,b):
            cost=a+b+(x[i]-x[l])+p+(y[r]-y[l])+p+(x[r]-x[j])
            return cost
        base=run(x,y,a,b)
        assert base==a+b+x[r]+y[r]-x[l]-y[l]+2*p+x[i]-x[j]
        for k in range(i+1,j-2,3):
            def gain(a,b):
                return 2*p+x[b]-x[a]-y[b]+y[a]
            assert gain(k,k+1)+gain(k+1,k+2)-gain(k,k+2)==2*p
            tau+=rng.choice([0,gain(k,k+1),gain(k+1,k+2),gain(k,k+2)])
        assert (base+tau-a-b)%(2*p)==0
        assert (base+tau)%2==((a+x[i])+(b+x[j]-tau))%2
        n+=1
    return n

if __name__=="__main__":
    rng=Random(779201)
    print("light chain residue tests:",light(rng))
    print("sweep prices and marker parities:",sweep(rng))
