"""Finite checks for positive-density cycles and disordered rails."""
from random import Random
from itertools import combinations
from fractions import Fraction as F

import networkx as nx


def edges(P):
    return {(min(u,v),max(u,v)) for u,v in zip(P,P[1:]+P[:1])}


def pieces(edge_set):
    J=nx.Graph()
    J.add_edges_from(edge_set)
    cycles=[]
    while J.number_of_edges():
        C=nx.find_cycle(J)
        cycles.append({(min(u,v),max(u,v)) for u,v in C})
        J.remove_edges_from(C)
    return cycles


def difference_rounds():
    rng=Random(38494)
    intact=dropped=0
    for trial in range(450):
        m=rng.randrange(30,130)
        C=list(range(m))
        edits=inserted=removed=0
        while 5*len(C)>3*m:
            k=rng.randrange(2,len(C)//6+1)
            new=C[k:]
            i,j=sorted(rng.sample(range(len(new)),2))
            new=new[:i]+new[i:j][::-1]+new[j:]
            if rng.randrange(2):
                new.append(m+edits)
            A,B=edges(C),edges(new)
            F=pieces(A^B)
            assert len(F)<=len(B-A)+1
            hit={v for e in B-A for v in e}
            for i in range(len(C)):
                block=[C[t%len(C)] for t in range(i,i+4)]
                if not hit.isdisjoint(block):
                    continue
                old=edges(block)&A
                if old<=B:
                    intact+=1
                else:
                    assert any(old<=p for p in F)
                    dropped+=1
            inserted+=len(B-A)
            removed+=sum(map(len,F))
            edits+=1
            C=new
        assert removed==m-len(C)+2*inserted
    return intact,dropped


def subdivision():
    rng=Random(8519)
    count=0
    for n in range(12,66):
        active={i for i in range(n) if rng.randrange(4)==0}
        for t in range(3,n//2+1):
            sparse=set()
            for a,b in combinations(range(n+1),2):
                if b-a>=t:
                    current=set(range(a,b))
                    if len(current&active)*6<len(current):
                        sparse.update(current)
            assert 6*len(sparse&active)<=2*len(sparse)
            groups=[]
            pos=0
            while pos<n:
                if pos in sparse:
                    pos+=1
                    continue
                end=pos+1
                while end<n and end not in sparse:
                    end+=1
                groups.extend(set(range(k,min(k+t,end))) for k in range(pos,end,t))
                pos=end
            for u in range(n):
                piece=set(range(u,min(n,u+t)))
                assert sum(bool(piece&g) for g in groups)<=2
                count+=1
    return count


def budgets():
    checks=0
    for j in range(1,40):
        a=F(1,j)
        sigma=a/10
        ex=[sigma/10**12]
        for i in range(j):
            ex.insert(0,a*ex[0]/10000)
        delta=a*ex[0]/10
        for i,u in enumerate(ex):
            loss=154*sum(ex[:i])
            assert delta+loss<=a*u/2
            assert loss+10**9*u<sigma
            assert loss+500001*u<sigma
            checks+=1
    return checks


if __name__=="__main__":
    print("intact and transferred arcs",*difference_rounds())
    print("sparse trimming and fragment bounds",subdivision())
    print("density budgets",budgets())
