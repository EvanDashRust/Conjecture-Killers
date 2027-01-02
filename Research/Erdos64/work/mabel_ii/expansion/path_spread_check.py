"""Real switches on nested alternatives and two stages of interval growth."""
from random import Random
from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
import networkx as nx

rng=Random(641973)
checks=Counter()


def physical():
    for n in range(4,13):
        length=3*n+9
        pos=[(i, length-i) for i in range(n)]
        for trial in range(3):
            P=nx.path_graph(length+1)
            paths=[]
            h=sorted([rng.randint(0,10) for i in range(n)],reverse=True)
            q=length+1
            for i,(u,v) in enumerate(pos):
                l=v-u+h[i]
                arm=[u]+list(range(q,q+l-1))+[v]
                nx.add_path(P,arm)
                q+=l
                extra=arm[:1]+[q]+arm[3:]
                nx.add_path(P,extra)
                q+=1
                paths.append((arm,extra))
                assert len(arm)-len(extra)==1
            # Two separate fixed approaches on omitted outer and inner rungs.
            apex=q
            for i in (0,n-1):
                P.add_edge(paths[i][0][2],apex)
            gains=[]
            for j in range(1,n-2,2):
                a,b=pos[j]
                c,d=pos[j+1]
                gain=2*(b-c)+h[j]+h[j+1]
                assert gain==(len(paths[j][0])-1)+(len(paths[j+1][0])-1)+b-d-c+a
                gains.append(gain)
            assert all(x>y for x,y in zip(gains,gains[1:]))
            for opts in product((0,1,2),repeat=len(gains)):
                walk=[apex]+paths[0][0][2::-1]
                target=(n-1)+6
                for j,k in enumerate(opts,1):
                    a,b=pos[2*j-1]
                    c,d=pos[2*j]
                    walk.append(a)
                    if not k:
                        walk.append(c)
                        continue
                    walk+=paths[2*j-1][k-1][1:]
                    walk+=paths[2*j][0][::-1]
                    target+=gains[j-1]-(k-1)
                walk+=list(range(walk[-1]+1,n))+paths[-1][0][1:3]
                assert nx.is_simple_path(P,walk) and P.has_edge(walk[-1],apex)
                assert len(walk)==target
                checks["independent switches on a cycle"]+=1


def intervals():
    # Binary changes with disjoint gain indices.
    for _ in range(400):
        scale=rng.randrange(70,380)
        gains=sorted(rng.sample(range(scale,6*scale),rng.randrange(14,22)))
        W=max(y-x for x,y in zip(gains[::2],gains[1::2]))
        masks=(1<<(W+1))-1
        L=0
        for x,y in zip(gains[::2],gains[1::2]):
            masks=(masks<<x)|(masks<<y)
            W+=y-x
            L+=x
            assert masks==((1<<(W+1))-1)<<L
            checks['interval extensions']+=1
    for m in range(2,24):
        for _ in range(60):
            S=sorted(rng.sample(range(6*m),m))
            assert sum(S[~i]-S[i] for i in range(m//2))>=m*m//4
            checks["extreme pair spreads"]+=1


def bands():
    for _ in range(500):
        # Random binary interval refinement with at least one strict
        # step on both sides. Child weights add to less than the parent.
        b=rng.randint(120,3000)
        runs=[(b,0)]
        tops=Counter()
        while runs:
            r,par=runs.pop()
            L=1<<(r.bit_length()-1)
            if par==0 or par>=2*L:tops[L]+=1
            if r<7:continue
            a=rng.randint(1,r-3)
            h=r-2-a
            assert sum(v>=L for v in (a,h))<=1
            checks['no branching inside a band']+=1
            runs.extend([(a,r),(h,r)])
        for L,v in tops.items():
            assert v*L<=b
            checks["band tops"]+=1


def arithmetic():
    for u in range(4,32):
        L=10**(20*u)
        remaining=10**(18*u)//5
        main=10**(14*u)
        small=10**(10*u)
        pairs=10**(11*u)
        assert (remaining-small)//2-6*10**(16*u)>main
        assert (remaining-small-2*main)//(6*10**(6*u)+1)>pairs
        assert pairs*pairs//4>6*L
        assert (remaining-small-2*main-pairs)*L>(6+12*small+6*main+6*pairs)*L
        for g in range(1,150):
            assert 24*g*10**(5*u)<small//2
            assert small//2>10**(4*u)
            checks['scale margins']+=1
    for D in range(12,150):
        for K in range(1,12):
            for B in range(0,D//3+1):
                assert 2*F(D-B,2)>=2*B
                lam=F(1,100)
                if D>100:
                    assert lam*D>1
                assert (K+1)*D>=D+B
                checks["branch margins"]+=1


if __name__=="__main__":
    physical()
    intervals()
    bands()
    arithmetic()
    for key in sorted(checks):
        print(key,checks[key])
