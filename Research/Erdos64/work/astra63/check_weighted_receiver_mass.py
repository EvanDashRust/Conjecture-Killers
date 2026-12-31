"""Finite arithmetic and route-layout tests for weighted_receiver_mass.
The synthetic tracks carry no minimum-degree or one-defect guarantee."""
from random import Random
from math import gcd
from itertools import product
rnd=Random(123843921)


def low_closure(H,Q,D):
    assert H>2 and Q & (Q-1)==0
    m=next(i for i in range(1,H+1) if (2*i*Q-D)%H==0)
    root=rnd.choice([0,H//2] if H%2==0 else [0])
    first=last=None
    vertices=[]
    edges=[]
    def add(x,length):
        assert x not in vertices and length>0
        vertices.append(x)
        edges.append(length)
    length=0
    for r in range(m):
        # Two independent appearances at this label. Their local prices and
        # pole potentials can differ. Their global coordinates agree mod H.
        a=rnd.randrange(H)
        b=rnd.randrange(1,8)*H+a
        phi1=rnd.choice([0,H//2] if H%2==0 else [0])
        phi2=rnd.choice([0,H//2] if H%2==0 else [0])
        left=(a-root-phi1)%H+H
        right=(root-phi2-b)%H+H
        assert (left+right+phi1+phi2)%H==0
        if r>0:
            add((r,'left'),(last+phi1)%H+H)
        else:
            first=phi1
            vertices.append((r,'left'))
        add((r,'left-site'),left)
        add((r,'label'),Q)
        add((r,'right-site'),Q)
        add((r,'right'),right)
        last=phi2
    needed=D-sum(edges)
    assert needed>0 and needed%H==(first+last)%H
    assert len(set(vertices))==len(vertices)
    return m


def loss_test():
    # random vertex runs on a line decorated with disjoint off-line links
    count=0
    for _ in range(500):
        g=rnd.randint(2,35)
        pos=[]
        p=0
        slots=[]
        off={}
        for i in range(rnd.randint(30,80)):
            k=rnd.randrange(2,g+1)
            slots.append(set(range(p,p+k+1)))
            off[-i-1]=i
            pos.extend((a,i) for a in range(p+1,p+k))
            p+=k
        r=rnd.randrange(1,35)
        bad=rnd.sample(range(-len(slots),p),5)
        used={i for i,S in enumerate(slots) if not S.isdisjoint(bad)}
        used.update(off[i] for i in bad if i in off)
        for direction in [-1,1]:
            lost=0
            for x,i in pos:
                end=min(slots[i]) if direction<0 else max(slots[i])
                segment={end+k*direction for k in range(r+1)}
                if i in used or min(segment)<0 or max(segment)>p or segment.intersection(bad):
                    lost+=1
            assert lost<=(len(bad)+2)*(4*g+2*r+1)
            count+=1
    return count


def image():
    n=0
    for q1,q2 in product([1<<j for j in range(9)],repeat=2):
        for gap in range(1,1300):
            first={q1,1024-q1}
            second={gap+q2,gap+1024-q2}
            assert len(first&second)<=1
            if first&second:
                amount=gap+q1+q2
                assert amount>=4 and amount&(amount-1)==0
                n+=1
    return n


def exponents():
    # Write n in R units as n>=R^1000. No attempt to bound constants.
    assert 325+40+8 < 1000-2
    assert 40-2 > 24 and 25 < 40-2
    assert 2+4 < 10 and 10+2 < 16
    assert 2+2-16 < -2 and 2-16 < -14+1
    assert 1000-16 > 5


if __name__=='__main__':
    vals=[low_closure(H,1<<j,1<<40) for H in range(3,140)
          for j in range(12) if H&(H-1)]
    print('power classes, cyclic label visits, maximum visits:',len(vals),sum(vals),max(vals))
    print('directional loss bounds:',loss_test())
    print('two-image coincidences:',image())
    exponents()
    print('exponent separations: passed')
