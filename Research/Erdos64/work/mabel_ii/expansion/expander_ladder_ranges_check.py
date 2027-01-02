"""Finite checks for several-rung extraction and disjoint rank jumps."""
from fractions import Fraction as F
from random import Random
from itertools import product

import networkx as nx


def v(rank,side):
    return ("v",rank,side)


def gap(rank,side):
    return ("gap",rank,side)


def mid(rank):
    return ("mid",rank)


def step(i,choice):
    if choice<2:
        return gap(i,choice)
    if choice<4:
        return v(i,choice-2)
    return mid(i)


def go(start,stop,x,y,first,last):
    i,j=start,stop
    a,b=step(i,x),step(j,y)
    if x<4:
        first=x%2
    if y<4:
        last=y%2
    M=[v(i,first)]
    if a!=M[-1]:
        M.append(a)
    M.extend([("step",i,j),b])
    if b==mid(j):
        M.append(v(j,last))
    if M[-1]==v(j,last):
        M.append(gap(j,last))
    M.append(v(j+1,last))
    side=1-first
    N=[v(i,side)]
    full=0
    for t in range(i+1,j+2):
        N.extend([gap(t-1,side),v(t,side)])
        if t<j and (t<j-1 or side==last):
            side=1-side
            N.extend([mid(t),v(t,side)])
            full+=1
    assert full>=j-i-2
    assert side==1-last and len(set(M+N))==len(M)+len(N)
    return {first:M,1-first:N}


def jumps():
    total=0
    rng=Random(57219)
    selections=list(product(range(5),range(5),range(2),range(2)))
    for span in range(6,15):
        for a in selections:
            first=go(2,2+span,*a)
            for _ in range(3):
                j=span+4
                last=go(j,j+span,*rng.choice(selections))
                routes=[]
                for side in (0,1):
                    route=first[side]
                    d=route[-1][-1]
                    routes.append(route+[gap(j-1,d)]+last[d])
                assert routes[0][-1]!=routes[1][-1]
                joined=routes[0]+[mid(j+span+1)]+routes[1][::-1]
                assert len(joined)==len(set(joined))
                total+=1
    return total


def hall():
    rng=Random(35430)
    tests=0
    for m in range(2,13):
        for s in range(1,10):
            k=25*s
            owners=list(range(m*k//s))*s
            rng.shuffle(owners)
            t=k//(5*s)
            B=nx.Graph()
            left=[(j,i) for j in range(m) for i in range(t)]
            for j,i in left:
                for q in owners[j*k+3*k//4:(j+1)*k]:
                    B.add_edge((j,i),q)
            sol=nx.bipartite.maximum_matching(B,top_nodes=left)
            assert all(x in sol for x in left)
            tests+=1
    return tests


def rates():
    tests=0
    for x in range(1,99):
        a=F(x,1000)
        for y in range(1,100-x):
            b=F(y,1000)
            k=F(1,2)-a-b
            assert k>b
            assert 4*a+4*b<k
            assert 2*k-b>1-k
            tests+=1
    return tests


if __name__=="__main__":
    print("paired rank-track traversals",jumps())
    print("Hall allocations",hall())
    print("strict ladder margins",rates())
