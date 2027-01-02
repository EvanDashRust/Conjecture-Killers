"""Run python -B shared_damaged_descent_check.py. Finite counting controls."""
from random import Random
from fractions import Fraction as F
from itertools import product

rng = Random(287100)


def transfers():
    single=both=coincidences=0
    for _ in range(500):
        pairs = [(0,0)]
        for j in range(100):
            x,y = pairs[-1]
            dx,dy = rng.choice([(0,0),(0,1),(1,0),(1,1)])
            pairs.append((x+dx,y+dy))
        assigned=set()
        receiving = [[],[]]
        for index in rng.sample(range(len(pairs)),len(pairs)):
            pair = pairs[index]
            fresh = [i for i in range(2) if (i,pair[i]) not in assigned and rng.randrange(3)]
            if len(fresh)==1:
                single+=1
            if len(fresh)==2:
                both+=1
            for i in fresh:
                assigned.add((i,pair[i]))
                receiving[1-i].append((pair[1-i],pair[i],index))
        for rows in receiving:
            assert len(rows)==len({v for _,v,_ in rows})
            assert len(rows)==len({i for _,_,i in rows})
            coincidences+=len(rows)-len({u for u,_,_ in rows})
        assert sum(map(len,receiving))==len(assigned)
    return single,both,coincidences


def images():
    tested=0
    for t in range(2,9):
        powers=[2**i for i in range(t)]
        U=2**(t+1)
        for a,b in product(range(10),repeat=2):
            for p,q in product(powers,repeat=2):
                if a==b and p==q:
                    continue
                I={a+p,a-p+U}
                J={b+q,b-q+U}
                assert len(I)==len(J)==2
                if I&J:
                    assert a!=b
                    assert len(I&J)==1
                    c=p+q+abs(a-b)
                    assert c&(c-1)==0
                tested+=1
    return tested


def drops():
    for length in range(1,100):
        for _ in range(20):
            code=[]
            for j in range(length):
                isparallel=(not code or code[-1]!=0) and rng.randrange(2)
                code.append(0 if isparallel else rng.randrange(1,10))
            assert sum(code)>=(length-1)//2
            thru = [i for i,x in enumerate(code) if x==0]
            assert all(sum(code[i:j])>0 for i,j in zip(thru,thru[1:]))
    G=10**7
    assert F(500,G)+F(6000,G)<F(1,100)
    assert F(2,3)*(1+F(100*4,10**6))<F(7,10)
    return 1980


if __name__=="__main__":
    print("Single, double, repeated transfers",*transfers())
    print("Same and different station tests",images())
    print("Possible zero advances",drops())
