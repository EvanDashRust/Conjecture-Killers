"""Geometric controls at a price gap. These are not dyadic-free witnesses."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


C=Counter()
rng=Random(1887)


def path_ok(G,Q):
    assert len(Q)==len(set(Q))
    assert all(G.has_edge(u,v) for u,v in zip(Q,Q[1:]))


def circle_ok(G,C):
    path_ok(G,C)
    assert len(C)>=3 and G.has_edge(C[-1],C[0])


def capture():
    # Ordinary cut case. Unless the U ends are linked, one possible
    # shortest route does not have a return through the flank touched by E.
    for n in range(16,51):
        for side in (0,1):
            G=nx.Graph()
            A=[(0,i) for i in range(n+1)]
            B=[(1,i) for i in range(n+1)]
            nx.add_path(G,A)
            nx.add_path(G,B)
            E=[(side,0),'flank','e','middle',(side,n)]
            nx.add_path(G,E)
            G.add_edge((1-side,n),'middle')
            U={A[0],B[0]}
            V={A[-1],B[-1]}
            D={'flank','middle','e'}
            assert not nx.is_connected(G.subgraph(D|U|V))
            nx.add_path(G,[A[0],'outer',B[0]])
            D.add('outer')
            assert nx.is_connected(G.subgraph(D|U|V))
            for i in range(2,n-1,4):
                G.add_edge(A[i],B[i])
            G.add_edge(B[1],B[3])
            J=G.subgraph(set(G)-D)
            W=min((nx.shortest_path(J,x,y) for x in U for y in V),key=len)
            m=len(W)-1
            dist=nx.multi_source_dijkstra_path_length(G,D|U|V,weight=None)
            assert all(dist[x]==min(i,m-i) for i,x in enumerate(W))
            a=(3*m+7)//8
            b=(5*m)//8
            assert nx.shortest_path_length(G,W[a],W[b])==b-a
            flank=nx.shortest_path(G.subgraph(D|U|V),W[0],W[-1])
            route=W[1:a+1][::-1]+flank+W[b:-1][::-1]
            path_ok(G,route)
            x=W[m//2]
            separation=min(nx.shortest_path_length(G,x,t) for t in route)
            C['one-step rounding failures']+=separation<m/8-1
            assert separation>=m/8-2
            C['bounded route checks']+=1
            C['missing outer connections']+=1


def order():
    # Alternating staircases. Add offered switches at the actual high
    # coordinate of each retained step, including steps with a repeated tip.
    for _ in range(300):
        n=rng.randrange(4,26)
        old=[0,0]
        corners=[tuple(old)]
        rows=[]
        for j in range(n):
            rail=rng.randrange(2)
            d=rng.randint(32,93)
            other=rng.choice([0,0,1,2])
            new=[*old]
            new[rail]+=d
            new[1-rail]+=other
            corners.append(tuple(new))
            arm=[*old]
            arm[rail]+=d-3
            arm[1-rail]+=rng.randint(0,other)
            rows.append((rail,tuple(arm)))
            old=new
            C['equal opposite tips']+=not other
        G=nx.Graph()
        for s in (0,1):nx.add_path(G,[(s,j) for j in range(old[s]+1)])
        for i,(x,y) in enumerate(corners):
            nx.add_path(G,[(0,x),('c',i),(1,y)])
        for i,(s,(x,y)) in enumerate(rows):
            nx.add_path(G,[(0,x),('a',i),(1,y)])
            cycle=[('c',i)]
            u,v=corners[i],corners[i+1]
            cycle.extend((s,t) for t in range(u[s],v[s]+1))
            cycle.append(('c',i+1))
            cycle.extend((1-s,t) for t in range(v[1-s],u[1-s]-1,-1))
            circle_ok(G,cycle)
            C['bracket cycles']+=1
        rail=rows[0][0]
        z=0
        Q=[]
        for i,(s,arm) in enumerate(rows):
            assert z<=corners[i][s] and s==rail
            if i+1<n and s!=rows[i+1][0]:
                Q.extend((s,t) for t in range(z,arm[s]+1))
                Q.append(('a',i))
                z=arm[1-s]
                rail=1-rail
        Q.extend((rail,t) for t in range(z,old[rail]+1))
        path_ok(G,Q)
        assert len(Q)-1>=sum(old)-5*n
        C['ordered traverses']+=1


def labels():
    for m in range(2,7):
        for _ in range(25):
            X=nx.random_labeled_tree(9,seed=rng.randrange(100000))
            L=list(range(10,10+m))
            for j in L:
                for k in rng.sample(range(9),1+rng.randrange(2)):X.add_edge(j,k)
            prices={}
            for x,y in combinations(L,2):
                H=X.subgraph(list(range(9))+[x,y])
                prices[x,y]={len(p)-1 for p in nx.all_simple_paths(H,x,y)}
            M=max(max(v) for v in prices.values())
            caps=[]
            for mask in range(1,2**(m-1)):
                A={10+j for j in range(m) if (mask>>j)&1}
                offers=set().union(*(V for (x,y),V in prices.items()
                                     if (x in A)!=(y in A)))
                assert 2*max(offers)>=M
                caps.append(offers)
                C['actual label cuts']+=1
            for a in range(1,M+1):
                for b in range(a,M+1):
                    H=nx.Graph()
                    H.add_nodes_from(L)
                    for e,V in prices.items():
                        if any(a<=v<=b for v in V):H.add_edge(*e)
                    assert nx.is_connected(H)==all(any(a<=v<=b for v in V) for V in caps)
                    C['band projections']+=1
    for u in range(5,45):
        D=1<<((2*u-1).bit_length())
        for l in range(2,u):
            m=D-l
            gamma_n=u-l
            for p in range(m-(gamma_n*m)//(4*u),m+1):
                assert l<=D-p<=u
                a,b='red','blue'
                inside=[a]+list(range(1,p))+[b]
                outside=[b]+list(range(p,D-1))+[a]
                X=nx.Graph()
                nx.add_path(X,inside)
                nx.add_path(X,outside)
                circ=inside+outside[1:-1]
                circle_ok(X,circ)
                assert len(circ)==D
                C['power complements']+=1


if __name__=='__main__':
    assert __debug__
    capture()
    order()
    labels()
    for k in sorted(C):print(k,C[k])
