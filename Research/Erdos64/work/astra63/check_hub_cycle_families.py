"""Finite controls on two disjoint selections and short cycle menus.

The theta and unit-chain tests use physical layouts. These controls
do not verify the earlier packing and covering arguments.
"""
from collections import Counter
from math import gcd
from random import Random
from itertools import product

rng=Random(67590)
tot=Counter()

def allocate(right,cap):
    # Each index on the right holds at most cap actual assignments.
    sizes=Counter(y for r in right for y in r)
    demands={y:k//cap for y,k in sizes.items()}
    match={}
    def go(y,seen):
        for j,labels in enumerate(right):
            if j in seen or y not in labels:
                continue
            seen.add(j)
            if j not in match or go(match[j],seen):
                match[j]=y
                return True
        return False
    for y,count in demands.items():
        for _ in range(count):
            assert go(y,set())
    got=Counter(match.values())
    assert all(got[y]==count for y,count in demands.items())
    assert all(y in right[j] for j,y in match.items())
    tot["Hall selections verified"]+=1
    return match

def both():
    for case in range(500):
        b=rng.randint(4,20)
        labels=list(range(rng.randint(1,6)))
        comp=rng.randint(5,22)
        base=[[rng.choice(labels) for _ in range(rng.randint(1,3))]
              for j in range(comp*b)]
        old=Counter(y for block in base for y in block)
        picked=allocate(base,3)
        # Simulate the list immediately before the second selection.
        groups=[[]for j in range(comp)]
        for j,y in picked.items():groups[j//b].append(y)
        discarded=Counter()
        for j,group in enumerate(groups):
            c=Counter(group)
            for y,k in c.items():
                if k<3:discarded[y]+=k
            groups[j]=[y for y in group if c[y]>=3]
        selected=allocate(groups,b)
        amount=Counter(selected.values())
        for y,m in old.items():
            assert m<=3*(discarded[y]+b*(amount[y]+1))+2
        assert all(groups[j].count(y)>=3 for j,y in selected.items())
        tot["distinct components allocated"]+=len(selected)

def dyadic(k):
    return k>0 and k&(k-1)==0

def physical():
    for a,m,b in product(range(2,19),[1,2],range(2,19)):
        x="middle"; y="center"
        legs=[[y]+[(i,j) for j in range(d-1)]+[x] for i,d in enumerate((a,m,b))]
        lengths=[]
        for i,j in [(0,1),(1,2),(0,2)]:
            route=legs[i]+legs[j][-2::-1]
            assert route[0]==route[-1] and len(route)==len(set(route))+1
            lengths.append(len(route)-1)
        assert lengths[0]+lengths[1]-lengths[2]==2*m
        if any(dyadic(k) for k in lengths):continue
        assert 4%gcd(*lengths)==0
        test_prices(lengths)
        tot["theta menus"]+=1
    for d in range(3,40):
        if dyadic(d) or dyadic(d+1):continue
        paths=[["center","a"]+[(s,j) for j in range(d+s-3)]+["b","center"]
               for s in [0,1]]
        assert [len(p)-1 for p in paths]==[d,d+1]
        assert all(p[0:2]==paths[0][0:2] and p[-2:]==paths[0][-2:] for p in paths)
        assert all(len(set(p))==len(p)-1 for p in paths)
        test_prices([d,d+1])
        tot["fixed-end unit menus"]+=1

def test_prices(a):
    lo=min(a);g=gcd(*a);H=max(a)
    # Every desired residue represented using at most lo/g - 1 nonzero entries.
    rep={0:0}
    for _ in range(lo//g-1):
        extend=dict(rep)
        for k,value in rep.items():
            for item in a:
                val=value+item
                if val%lo not in extend:extend[val%lo]=val
        rep=extend
    assert set(rep)==set(range(0,lo,g))
    q=8*H*H
    for s in [H*H+(k-H*H)%lo for k in rep]+[q*lo-(q*lo-k)%lo for k in rep]:
        value=rep[s%lo]
        assert value<=H*H and (s-value)%lo==0
        assert s//lo<=q
        tot["checked endpoint residues"]+=1
    target=1<<((H*H-1).bit_length())
    while target<=q*lo:
        assert target%g==0 and target not in a
        assert rep[target%lo]<=target
        tot["dyadic multisums"]+=1
        target*=2

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    both();physical()
    for name,count in tot.items():print(name,count)
    print("all assertions passed")
