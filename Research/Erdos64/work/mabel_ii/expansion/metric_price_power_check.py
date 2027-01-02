"""Finite controls for metric_price_power.md. Requires assertions and NetworkX."""
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from pathlib import Path
from random import Random
import sys
import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'astra63'))
from check_gap_parity import trails
from check_quantitative_strip import crossing_test, envelope_test, hub_test

C = Counter()
rng = Random(641214)


def forest():
    # Each emitter has a short arm to a listed landing.
    for _ in range(640):
        roots = list(range(6))
        F = nx.Graph()
        F.add_nodes_from(roots)
        sources = list(range(60,98))
        raw = {}
        for x in sources:
            k = rng.randrange(1,8)
            rail = [x]+rng.sample(range(6,60),k)+[rng.choice(roots)]
            raw[x] = rail
            nx.add_path(F,rail[1:])
        # Optional converted links use a unique approach into an ordinary arm.
        for x in range(98,108):
            y = rng.choice(sources)
            j = rng.randrange(1,len(raw[y])-1)
            raw[x] = [x,x+20]+raw[y][j:]
            nx.add_path(F,raw[x][1:])
            C["promoted links"] += 1
        parent = {r:None for r in roots}
        todo = deque(roots)
        while todo:
            x = todo.popleft()
            for w in F[x]:
                if w not in parent:
                    parent[w]=x
                    todo.append(w)
        final = {}
        for i,line in raw.items():
            Q=line[:2]
            while Q[-1] not in roots:
                Q.append(parent[Q[-1]])
            assert len(Q)<=len(line) and len(Q)==len(set(Q))
            if Q[-1]!=line[-1]:
                C["changed actual landing"]+=1
            final[i]=Q
        for x in rng.sample(list(raw),6):
            u=final[x]
            for y,v in final.items():
                if y==x:continue
                common=set(u)&set(v)
                if u[-1]!=v[-1]:
                    assert not common
                else:
                    z=next(w for w in u if w in common)
                    assert u[u.index(z):]==v[v.index(z):]
                    W=u[:u.index(z)+1]+v[:v.index(z)][::-1]
                    assert len(W)==len(set(W)) and W[0]==x and W[-1]==y
                    assert len(W)-1<=len(u)+len(v)-2
                    C["first meeting joins"]+=1


def lifted():
    # Contracted names, common off-path branch per destination.
    for n in range(2,7):
        for _ in range(68):
            def other(x):
                return rng.choice([u for u in range(n+1) if u!=x])
            A=[other(x) for x in range(n)]
            B=[other(x) for x in range(1,n+1)]
            for Q in trails(A,B):
                if not any(a or b for _,a,b,_ in Q):
                    continue
                P=[0]
                for i,a,b,orient in Q:
                    l,r=i*60,(i+1)*60
                    W=list(range(l+9*a,r-9*b+1))
                    if a:W=[60*A[i],("branch",A[i])]+W
                    if b:W+=[("branch",B[i]),60*B[i]]
                    if orient<0:W.reverse()
                    assert P[-1]==W[0]
                    if len(P)>1 and P[-2]==W[1] and isinstance(W[1],tuple):
                        P=P[:-1]+W[2:]
                        C["branch joins on lifted path"]+=1
                    else:
                        P+=W[1:]
                assert len(P)==len(set(P)) and P[-1]==n*60
                assert len(P)-1<n*60
                C["strictly shorter lifted paths"]+=1


def bounds():
    for k in [2,3,10,100,200,10**5]:
        B=100*k
        # Exact Bernoulli lower bound in the event calculation.
        p=Fraction(2,B**2)
        assert p*(1-2*B*k*p)>=Fraction(1,B**2)
        for r in [200,1000,3000]:
            R=10**9*k*r
            assert R-200*r>=25*r*(B+1)
            assert R-10**4*r-602*r>3*r
            q=10**5*r
            assert q//4//4-3*r>10*r
            C["numerical margins"]+=1
    # When the indicators shared by two requests are not checked, a pair
    # of groups of arbitrarily large size can have no private pair.
    for n in range(2,11):
        rows=[{(i,j) for j in range(n)} for i in range(n)]
        cols=[{(i,j) for i in range(n)} for j in range(n)]
        assert all(x&y for x,y in product(rows,cols))
        C["missing-degree controls"]+=1


def projection():
    for r in range(1,12):
        for x,y,i in product(range(15),repeat=3):
            if x+1<i and i+1<y:
                # Opposite rank intervals, matched tips spaced 10r apart.
                a,b=(x+1)*10*r,(y-1)*10*r
                assert i*10*r-a>=10*r and b-i*10*r>=10*r
                C['rank inversions']+=1
    # Spread a short connector across two far rails of a literal fan.
    for n in range(12,91):
        F=nx.path_graph(n)
        F.add_edges_from((n,i) for i in range(n))
        for i in range(3,n-4):
            P=list(range(i-2,i+3))
            Q=nx.shortest_path(F,P[0],P[-1])
            assert len(Q)-1<len(P)-1 and Q[1]==n
            C['coverage by real ears']+=1


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    crossing_test()
    envelope_test()
    hub_test()
    bounds()
    lifted()
    forest()
    projection()
    for key in sorted(C):
        print(key,C[key])
