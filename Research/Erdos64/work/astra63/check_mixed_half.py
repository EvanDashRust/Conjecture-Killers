"""Finite order and residue tests for the mixed occupied station proof."""
from itertools import combinations
from collections import Counter
from random import Random

rng=Random(63506)
counts=Counter()
T=30


def stairs(a,b):
    s=1 if b>=a else -1
    return list(range(a,b+s,s))


def path(nodes, required, omitted, h):
    assert nodes[0]==0 and nodes[-1]==T
    assert len(nodes)==len(set(nodes))
    assert all(x in nodes for x in required)
    assert all(v not in nodes for v in omitted)
    assert h in nodes
    assert any((a==h or b==h) and abs(a-b)>1 for a,b in zip(nodes,nodes[1:]))
    counts["exterior_routes"]+=1


def contracts():
    # The absolute gaps here only keep tested special slots away from rail edges.
    for h in [-1,3,22]:
        for a1,a2,x,b2,b1 in combinations(range(6,16),5):
            for y in [18,20,24,26,28]:
                if h==22 and y<h:
                    path(stairs(0,b2)+stairs(h,T),range(a2,b2),[y],h)
                    continue
                earlier=stairs(0,h) if h==3 else stairs(0,a1)+[h]
                path(earlier+stairs(a2,x)+stairs(y,T),range(a2,x),
                     [u for u in range(16,y) if u!=h],h)
                if h==3:
                    later=stairs(0,h)+stairs(b2,x)
                elif h<0:
                    later=stairs(0,a1)+[h]+stairs(b2,x)
                else:
                    later=stairs(0,a1)+stairs(h,x)
                path(later+stairs(y,T),range(x+1,b2+1),
                     [u for u in range(max(16,h+1),y)],h)
                counts["ordered_pivots"]+=1


def residues():
    for g in range(1,129):
        for m in range(1,25):
            s={a*g+b for a in range(m+1) for b in range(g)}
            assert len(s)==(m+1)*g and min(s)==0 and max(s)==(m+1)*g-1
            counts["residue_fills"]+=1


def median():
    for length in range(2,200):
        for _ in range(40):
            a=[rng.randrange(2+length//5) for i in range(length)]
            pivot=sorted(a)[length//2]
            i=a.index(pivot)
            low=sum(t<pivot for t in a)
            assert low>=length//2-a.count(pivot)+1
            assert max(sum(t<pivot for t in a[:i]),sum(t<pivot for t in a[i+1:]))*2>=low
            counts["median_tie_checks"]+=1

if __name__=="__main__":
    contracts()
    residues()
    median()
    for key in sorted(counts):
        print(key,counts[key])
