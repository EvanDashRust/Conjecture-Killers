"""Local repetition and order of hits on disjoint paths."""
from itertools import product
from collections import Counter
from random import Random

rng=Random(640050)
cnt=Counter()


def transitions():
    for seq in product(range(4),repeat=8):
        requested=set()
        for v in set(seq):
            if len(set(seq))==1:
                break
            q=next(i for i,(a,b) in enumerate(zip(seq,seq[1:])) if a!=b and v in (a,b))
            requested.add(q)
        if not requested:
            continue
        pick=max(([q for q in requested if q%2==s] for s in (0,1)),key=len)
        assert 4*len(pick)>=len(set(seq))
        assert len({u for q in pick for u in (q,q+1)})==2*len(pick)
        cnt['multiple incidences']+=len(set(seq))


def charge():
    for _ in range(500):
        H=rng.randint(9,35)
        c=rng.randint(3,45)
        s=rng.randint(1,8)
        T=inc=U=0
        for _ in range(c):
            size=rng.randint(H,H*3//2)
            marks=[]
            while len(marks)<size:
                u=min(size-len(marks),rng.randint(1,35))
                labels=rng.sample(list(range(25))*s,min(u,25*s))
                assert max(Counter(labels).values())<=s
                U+=1
                marks+=labels
            T+=len(marks)
            inc+=len(set(marks))
        assert inc*2*H*s*U>=T*T
        cnt['joint charges']+=1
    for _ in range(1500):
        m=rng.randint(2,600)
        ends=sorted(rng.sample(range(1,m+1),rng.randint(0,min(m,50))))
        ends.append(m+1)
        lists=[list(range(u,v)) for u,v in zip([0]+ends,ends)]
        x,y=sorted(rng.sample(range(m+1),2))
        pieces=[p for L in lists for p in ([z for z in L if z<x],[z for z in L if z>y]) if p]
        assert len(pieces)<=len(lists)+2
        cnt['cut checks']+=1


if __name__=='__main__':
    transitions()
    charge()
    for k,v in sorted(cnt.items()):
        print(k,v)
