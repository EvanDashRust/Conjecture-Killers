"""Finite tests for active displacements, slab protection and exponents."""
from fractions import Fraction as F
from itertools import combinations,permutations

import networkx as nx


def dominant():
    total=0
    for n in range(2,8):
        for p in permutations(range(n)):
            rows=[]
            for i,j in enumerate(p):
                if i!=j:
                    rows.append((abs(j-i),min(i,j),max(i,j),i,j))
            active=[]
            cover=set()
            for d,l,u,i,j in sorted(rows,reverse=True):
                if any(hi>=l and lo<=u and a>2*d for a,lo,hi,_,_ in rows):
                    continue
                surplus=[(x,y) for x,y in enumerate(p)
                         if (i<j and x>i and y<j) or (i>j and y>j and x<i)]
                assert len(surplus)>=d
                assert all(l-2*d<=min(x,y) and max(x,y)<=u+2*d for x,y in surplus)
                a,b=l-2*d,u+2*d
                if all(b<c or a>e for c,e in active):
                    active.append((a,b))
                    cover.update(range(a-5*d,b+5*d+1))
                total+=1
            assert all(set(range(l,u+1))<=cover for d,l,u,i,j in rows)
    return total


def orientations():
    total=0
    for n in range(2,6):
        for p in permutations(range(n)):
            X=nx.Graph()
            nx.add_path(X,range(n))
            nx.add_path(X,range(n,2*n))
            X.add_edges_from((a,b+n) for a,b in enumerate(p))
            def score(a,b):
                return max(sum((x<n)!=(y<n) for x,y in zip(q,q[1:]))
                           for q in nx.all_simple_paths(X,a,b))
            base=min(score(0,n-1),score(n,2*n-1))
            cross=score(n,n-1)
            assert 2*cross>=base or 2*min(score(0,n),score(n-1,2*n-1))>=base
            total+=1
    return total


def slab():
    total=0
    for n in (10,12,17):
        X=nx.Graph()
        x=list(range(n))
        y=list(range(n,2*n))
        z=list(range(2*n,3*n-1))
        nx.add_path(X,x)
        nx.add_path(X,y)
        nx.add_path(X,z)
        X.add_edges_from(zip(x,y))
        X.add_edges_from(zip(x,z))
        X.add_edges_from(zip(z,x[1:]))
        # Unit-rank travel, three disjoint channels through the middle.
        S=set(x[3:-3]+y[3:-3])
        for a,b in combinations(X,2):
            T=S-{a,b}
            assert T<=nx.node_connected_component(X.subgraph(set(X)-{a,b}),min(T))
            total+=1
        # Two tracks, through one inner rung. Ends stay paired outside
        # to inside even though the through-rung choice switches sides.
        C=[x[0]]+z+[x[-1]]
        i=n//2
        D=y[:i+1]+x[i:i+2]+y[i+1:]
        assert nx.is_path(X,C) and nx.is_path(X,D)
        assert set(C).isdisjoint(D)
    return total


def rates():
    count=0
    for i in range(1,60):
        delta=F(2,3)-F(1,10*2**i)
        slack=(2-3*delta)/10
        d=delta+slack
        assert delta+d<F(4,3)
        while d>=F(1,2):
            rho=delta+d
            b=1-1/rho+slack/100
            a=F(1,2)-2*b-slack/100
            assert a>0 and a+2*b<F(1,2)
            new=2*rho-2+slack
            assert rho*(F(1,2)-a)<new<d
            d=new
            count+=1
    return count


if __name__=="__main__":
    print("dominant cases",dominant())
    print("two-order tests",orientations())
    print("slab losses",slab())
    print("strict renewal steps",rates())
