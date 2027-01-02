"""Run python -B shared_rank_clock_check.py with NetworkX.

Synthetic paths test the geometry without any dyadic exclusion.
"""
from itertools import combinations,product
from random import Random
from fractions import Fraction
import networkx as nx

rng = Random(992615)


def example(n,breaks,flips):
    price = 12
    a,b = "a","b"
    H = 1+n*(price+1)
    def x(t):
        return a if t==0 else (b if t==H else ("x",t))
    X = [x(t) for t in range(H+1)]
    V = [("v",i) for i in range(n)]
    W = []
    periods = {}
    last = 0
    for i in sorted(breaks|{n}):
        w = ("w",last)
        W += [w]*(i-last)
        periods[w] = 1+last*(price+1), i*(price+1)
        last = i
    U = [a]+V+[b]
    Z = [a]+list(dict.fromkeys(W))+[b]
    old = [[a],[a]]
    roles = 0
    for i,(v,w) in enumerate(zip(V,W)):
        if i in flips:
            roles ^= 1
        left = 1+i*(price+1)
        periods[v] = left,left+price
        pair = (v,w)
        for k in range(2):
            q = pair[k^roles]
            if old[k][-1]!=q:
                old[k].append(q)
    for row in old:
        row.append(b)
    G = nx.Graph()
    for p in old+[X,U,Z]:
        nx.add_path(G,p)
    for t,z in enumerate(X):
        periods[z] = t,t
    starts = []
    for i,v in enumerate(V):
        t = periods[v][0]+price//2
        starts.append(x(t))
        periods["p",i] = t,t
        periods["q",i] = t,t
        nx.add_path(G,[starts[i],("p",i),v])
        nx.add_path(G,[("p",i),("q",i),v])
    for u,v in G.edges:
        lo,hi = periods[u]
        l,h = periods[v]
        assert lo<=h+1 and l<=hi+1
    for path in old+[X,U,Z]:
        assert nx.is_simple_path(G,path)
        for u,v in zip(path,path[1:]):
            assert periods[u][1]+1==periods[v][0]
    assert set(old[0])&set(old[1])=={a,b}
    assert (len(old[0])+len(old[1])-2
            ==2*H-sum(h-l for l,h in periods.values()))
    assert nx.shortest_path_length(G.subgraph(set(G)-set(V)-set(W)),a,b)==H
    def cut(P,a,b):
        i,j=P.index(a),P.index(b)
        if i>j:
            return P[j:i+1][::-1]
        return P[i:j+1]
    def via_old(u,w,r):
        P = next(row for row in old if u in row)
        Q = next(row for row in old if w in row)
        assert P!=Q
        return cut(P,u,r)+cut(Q,r,w)[1:]
    counts = [0,0,0]
    for size in range(2,n+1,2):
        for indices in combinations(range(n),size):
            i,j=indices[0],indices[-1]
            gap = periods[starts[j]][0]-periods[starts[i]][0]
            for move in (0,1):
                p = [V[i]]
                for r,k in enumerate(indices):
                    arm=[starts[k],("p",k)]+([("q",k)] if move else [])+[V[k]]
                    if r%2==0:
                        arm.reverse()
                    assert p[-1]==arm[0]
                    p.extend(arm[1:])
                    if r<size-1:
                        l = indices[r+1]
                        join = (cut(X,starts[k],starts[l]) if r%2==0
                                else cut(U,V[k],V[l]))
                        p.extend(join[1:])
                p.extend(via_old(V[j],W[j],b)[1:])
                p.extend(cut(Z,W[j],W[i])[1:])
                p.extend(via_old(W[i],V[i],a)[1:])
                assert p[0]==p[-1] and len(p)-1==len(set(p))
                assert all(G.has_edge(v,w) for v,w in zip(p,p[1:]))
                assert len(p)-1<=sum(len(z)-1 for z in old)+3*gap+3*size
                counts[0] += 1
                counts[1] += W[i]==W[j]
                counts[2] += sum(i<t<=j for t in flips)%2
    return counts


def margins():
    count = 0
    for e in range(1,100):
        eta = Fraction(e,400)
        theta = 1-2*eta
        m = 1-eta
        for i in range(10):
            geodesic = 1+Fraction(i,10)
            assert theta<geodesic
            assert geodesic-max(0,geodesic-1)==1
            assert m-(m-theta)==1-2*eta
            count += 1
    return count


if __name__=="__main__":
    data = []
    for n in range(2,6):
        for code in product(range(3),repeat=n-1):
            breaks = {i+1 for i,c in enumerate(code) if c>0}
            flips = {i+1 for i,c in enumerate(code) if c>1}
            data.append(example(n,breaks,flips))
    print("Pairs of linkages",len(data))
    print("Cycles, repeated third boundary, switched roles",*map(sum,zip(*data)))
    print("Scale margins",margins())
