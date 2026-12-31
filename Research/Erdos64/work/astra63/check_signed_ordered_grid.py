"""Finite controls for the signed rank in shorter_three_lanes and the ordered grid.
Only positive sums enter the interval test. Python 3 standard library.
"""
from random import Random
from math import gcd
from collections import Counter
from itertools import product
rng=Random(633609)
stats=Counter()

def select_blocks(data):
    if not data:return []
    order=sorted(range(len(data)), key=lambda t:(data[t][1],-t))
    displacement=[0]*len(data)
    for b,a in enumerate(order): displacement[a]=b-a
    d=max(map(abs,displacement))
    if not d:return [([x],False) for x in data]
    rev=d not in displacement
    if rev:
        data=data[::-1]
        order=[len(data)-1-t for t in reversed(order)]
        displacement=[-i for i in displacement[::-1]]
    a=displacement.index(d)
    partners=[t for t in order[:a+d] if t>a]
    assert len(partners)>=d
    selected=[data[a]]+[data[t] for t in partners[:d]]
    before=data[:max(a-10*d-10,0)]
    after=data[a+10*d+11:]
    if rev:before,after=after[::-1],before[::-1]
    return select_blocks(before)+[(selected,rev)]+select_blocks(after)


def trial_ranks(heights):
    a=[(x,y,rng.randint(1,20)) for x,y in enumerate(heights)]
    blocks=select_blocks(a)
    assert sum(len(b) for b,r in blocks)*21>=len(a)
    for (p,_),(q,_) in zip(blocks,blocks[1:]):
        for j in [0,1]: assert max(v[j] for v in p)<min(v[j] for v in q)
    for b,rev in blocks:
        if len(b)<3:continue
        if rev:b=[(-x,-y,p) for x,y,p in b]
        x,y,w=b[0]
        r=max(t[0] for t in b)
        U=[]; V=[]
        for u,v,c in b[1:]:
            assert x<u and y>=v
            U.append(w+y-v+c+r-u)
            V.append(u-x+c+y-v)
            assert U[-1]-V[-1]==w+r+x-2*u
        assert len(set(u-v for u,v in zip(U,V)))==len(b)-1
        stats['signed rank blocks']+=1
    stats['ordered rung lists']+=1



def extend(bits,A):
    v=0
    for i in A:v |= bits<<i
    return v

def trials():
    for _ in range(520):
        d=rng.randint(3,14)
        g=rng.choice([1,2,4])
        pieces=[]
        reserve_sizes=[]
        for block in range(50):
            sets=[]
            L=1
            while True:
                A={0}
                while gcd(*A)!=1:A.add(rng.randint(1,d))
                sets.append(A)
                L=extend(L,A)
                vals=[i for i in range(L.bit_length()) if (L>>i)&1]
                if all(len({x%q for x in vals})==q for q in range(2,d+1)):break
            assert sum(max(a) for a in sets)+1==L.bit_length()
            reserve_sizes.append(L.bit_length()-1)
            pieces.extend(sets)
            stats['simultaneous reserves']+=1
        rng.shuffle(pieces)
        final=1
        for menu in pieces:final=extend(final,{g*x for x in menu})
        D=g*sum(reserve_sizes)
        assert all((final>>i)&1 for i in range(g,D,g) if D<=8*i<=7*D)
        assert 49*sorted(reserve_sizes)[1]<=sum(reserve_sizes)
        stats['full positive grid tests']+=1

if __name__=='__main__':
    for n in range(1,8):
        for ys in product(range(4),repeat=n):trial_ranks(ys)
    for _ in range(120):
        n=rng.randint(100,500)
        trial_ranks([rng.randrange(i,i+rng.randint(1,12)) for i in range(n)])
    trials()
    for k,v in sorted(stats.items()):print(f'{k} = {v}')
    print('Ordered price grid and signed rung checks passed.')
