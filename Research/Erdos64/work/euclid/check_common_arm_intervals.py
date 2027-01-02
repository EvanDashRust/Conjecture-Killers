"""Geometry and integer sums only. Synthetic arms need not satisfy comparison."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def addchain(g,a,b,n):
    p=[a]+[("w",g.number_of_edges(),j) for j in range(n-1)]+[b]
    nx.add_path(g,p)
    return p


def built(rng,cnt):
    T=nx.balanced_tree(2,3)
    leaves=[v for v in T if T.degree(v)==1]
    G=T.copy()
    sets={}
    prices={}
    for v in leaves:
        left=v
        menu={0:[v]}
        for j in range(4):
            right=("step",v,j)
            choices=range(5,10) if j<2 else (2,rng.randint(6,10))
            opts=[addchain(G,left,right,l) for l in choices]
            menu={value+len(p)-1:old+p[1:] for value,old in menu.items() for p in opts}
            left=right
        assert set(menu)==set(range(min(menu),max(menu)+1))
        prices[v]=menu
        sets[v]=set().union(*(set(t) for t in menu.values()))
    assert all(sets[x].isdisjoint(sets[y]) for x,y in combinations(leaves,2))
    two=list(zip(leaves[::2],leaves[1::2]))
    paths=[set(nx.shortest_path(T,x,y))|sets[x]|sets[y] for x,y in two]
    assert all(a.isdisjoint(b) for a,b in combinations(paths,2))
    for x,y in combinations(leaves,2):
        spine=nx.shortest_path(T,x,y)
        for n in range(34,60):
            a=next(i for i in prices[x] if n-i+1-len(spine) in prices[y])
            b=n-a+1-len(spine)
            walk=prices[x][a][::-1]+spine[1:]+prices[y][b][1:]
            assert len(walk)-1==n and nx.is_simple_path(G,walk)
            cnt["common paths"]+=1
    for d in range(4):
        for D in combinations(T,d):
            left=set(leaves)-set(D)
            comp=list(nx.connected_components(T.subgraph(set(T)-set(D))))
            assert len(comp)<=2*d+1
            assert max(len(left&c) for c in comp)*(2*d+1)>=len(leaves)-d
            cnt["tree deletions"]+=1


def arithmetic(cnt,rng):
    for q in range(250,501):
        # Exact integer sumset using one bit per length.
        w=rng.randint(15,25)
        t=(2*q+w-1)//w
        k=q//4
        assert t<k
        total=1
        low=top=0
        for j in range(k):
            p=rng.randint(q,105*q//100)
            if j<t:
                lo=rng.randint(1,p-w)
                nxt=0
                for v in range(lo,lo+w+1):
                    nxt |= total<<v
                total=nxt
                low+=lo
                top+=lo+w
            else:
                lo=rng.randint(1,p//5)
                total=(total<<lo)|(total<<p)
                low+=lo
                top+=p
            assert total==((1<<(top-low+1))-1)<<low
            cnt["full sums"]+=1


if __name__=='__main__':
    counts=Counter()
    rng=Random(640228)
    for _ in range(8):
        built(rng,counts)
    arithmetic(counts,rng)
    print(sorted(counts.items()))
