"""Rational parameter verification and local price assembly on actual components."""
from collections import Counter
from fractions import Fraction as F
from itertools import groupby
from math import comb
from random import Random
import networkx as nx

from radial_cycle_check import key


class P:
    """Small polynomials, with exact Bernstein coefficients on [0,1/10]."""
    def __init__(self,*a):
        self.a=list(map(F,a))
    def __add__(self,o):
        if not isinstance(o,P):o=P(o)
        a=[F(0)]*max(len(self.a),len(o.a))
        for s in self.a,o.a:
            for i,v in enumerate(s):a[i]+=v
        return P(*a)
    __radd__=__add__
    def __mul__(self,o):
        if not isinstance(o,P):o=P(o)
        a=[F(0)]*(len(self.a)+len(o.a)-1)
        for j,w in enumerate(self.a):
            for i,v in enumerate(o.a):a[i+j]+=w*v
        return P(*a)
    __rmul__=__mul__
    def __neg__(self):return self*(-1)
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return o+(-self)
    def positive(self):
        d=len(self.a)-1
        B=[sum(self.a[k]*F(comb(j,k),comb(d,k)*10**k)
               for k in range(j+1)) for j in range(d+1)]
        # At x=1/10 only the final coefficient remains.
        assert min(B)>=0 and B[-1]>0,B
        return B[-1]


def parameters():
    t=P(0,1)
    e=t*t*F(1,10**5)
    eta=e*F(1,20)
    rho=t*t*F(1,100)
    xi=10*e
    half=F(1,2)
    beta=half+e
    a=half-2*e
    rows=[a*(1-t*F(1,8))*(1+t)-beta,a*(1+xi)-beta,
          1-beta-a*(1+e),1+t-a*(2+xi),
          (1-t*t*half)*(1+t)*(1+t)-(1+rho)*(1+2*t),
          (1-t*half)*(1+t)-(1+rho),
          1-(2-4*t)*beta,beta*4*t-t,
          t-xi,rho-xi,t-2*rho,e-4*eta,
          t-eta,2-(2+xi)+(2*t),1-3*e-2*e]
    print("Bernstein certificates on (0,1/10] (terminal values)",
          " ".join(str(p.positive()) for p in rows))


def prices(G,s,t):
    return {len(w)-1 for w in nx.all_simple_paths(G,s,t)}


def excess(A):
    return max(j-i-i for i in A for j in A if j>=i and
               all(k in A for k in range(i,j+1)))


def test(G,Y,pairs,stats):
    rem=G.subgraph(set(G)-Y)
    selected=set().union(*(nx.node_connected_component(rem,x) for x,y in pairs))
    F0=G.subgraph(selected|Y).copy()
    F0.remove_edges_from(list(G.subgraph(Y).edges))
    mark=Y|{x for p in pairs for x in p}
    low={v for v in selected if G.degree(v)<3}
    units=[]
    e2unit={}
    kind={}
    whole=0
    for V in nx.connected_components(F0):
        if not V&selected:continue
        base=F0.subgraph(V)
        tree=nx.Graph()
        blocks={}
        for j,B in enumerate(nx.biconnected_components(base),1):
            tree.add_edges_from((-j,x) for x in B)
            blocks[-j]=base.subgraph(B)
        assert nx.is_tree(tree)
        while True:
            leaves={x for x in tree if tree.degree(x)<=1 and x not in mark}
            if not leaves:break
            tree.remove_nodes_from(leaves)
        special={x for x in tree if x<0 and (tree.degree(x)>=3 or set(tree[x])&mark)}
        chain=nx.utils.UnionFind(x for x in tree if x<0)
        for x in tree:
            if x>=0 and x not in mark and tree.degree(x)==2 and not set(tree[x])&special:
                chain.union(*tree[x])
        for S in chain.to_sets():
            i=len(units)
            H=nx.Graph()
            for x in S:
                H.add_edges_from(blocks[x].edges)
            assert nx.is_connected(H)
            for u,v in H.edges:e2unit[key(u,v)]=i
            units.append(H)
            whole+=len(H)
            if S&special:
                assert len(S)==1
                kind[i]="single"
            else:
                kind[i]="chain"
                assert set(H)&Y==set()
                if len(S)>1:stats['multi-block chains']+=1
    assert whole<=2*len(F0)
    r=1+len(Y)+len(pairs)
    assert len(units)<=16*r
    assert sum(len(set(H)&Y) for H in units)<=6*r
    seen=set()
    for x,y in pairs:
        raw=[]
        route=nx.shortest_path(rem,x,y)
        steps=[(u,v,e2unit[key(u,v)]) for u,v in zip(route,route[1:])]
        for i,g in groupby(steps,lambda e:e[2]):
            g=list(g)
            l,r=g[0][0],g[-1][1]
            assert i not in [z[0] for z in raw]
            H=units[i]
            J=H.subgraph(set(H)-Y)
            A=prices(J,l,r)
            assert A and min(A)==len(g)
            assert seen.isdisjoint(nx.node_connected_component(J,l))
            raw.append((i,A,nx.node_connected_component(J,l)))
            stats[kind[i]+' visits']+=1
        for _,_,Q in raw:seen.update(Q)
        add={0}
        for _,A,_ in raw:add={a+b for a in add for b in A}
        assert add==prices(rem,x,y)
        assert excess(add)>=sum(excess(A) for _,A,_ in raw)
        stats['distinct prices']+=len(add)
        stats['pairs']+=1
    stats['fixtures']+=1
    stats['original lows']+=len(low)
    stats['shared labels']+=sum(G.degree(v)>3 for v in Y)


def geometry():
    rng=Random(7909321)
    stats=Counter()
    for G in nx.graph_atlas_g():
        if len(G)<2:continue
        for k in (0,1,2):
            Y=set(rng.sample(sorted(G),k))
            pairs=[]
            for S in nx.connected_components(G.subgraph(set(G)-Y)):
                if len(S)>=2:
                    pairs.append(tuple(rng.sample(sorted(S),2)))
            if pairs:test(G,Y,pairs,stats)
    # Larger overlap with an actual common deleted vertex and variable
    # choices in each independent component along an ordinary chain.
    for length in range(2,7):
        G=nx.Graph()
        Y={0}
        pairs=[]
        for a in range(1,9):
            x=100*a
            for i in range(length):
                u=x+2*i
                nx.add_cycle(G,[u,u+1,u+2])
            y=x+2*length
            G.add_edges_from([(0,x),(y,0)])
            pairs.append((x,y))
        test(G,Y,pairs,stats)
    print("Price assembly",dict(sorted(stats.items())))


if __name__=='__main__':
    parameters()
    geometry()
