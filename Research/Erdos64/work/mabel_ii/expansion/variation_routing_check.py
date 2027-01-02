"""Finite interfaces in variation_routing.md."""
from collections import Counter
from itertools import permutations,combinations,pairwise
from random import Random
import networkx as nx

cnt=Counter()
rng=Random(640051)


def gates():
    for _ in range(100):
        k=rng.randint(3,9)
        V=4*k
        G=nx.path_graph(V)
        for i in range(3*k):
            G.add_edge(i,i+k)
        for i in range(k):
            G.add_edge(*rng.sample(range(V),2))
        N=nx.DiGraph()
        s,t=-2,-1
        for v in G:
            N.add_edge(2*v,2*v+1,capacity=1,weight=0)
        for u,v in G.edges:
            w=rng.randint(1,k*k)
            G[u][v]['w']=w
            N.add_edge(2*u+1,2*v,weight=w)
            N.add_edge(2*v+1,2*u,weight=w)
        for v in range(k):
            N.add_edge(s,2*v,weight=0)
            N.add_edge(2*(v+3*k)+1,t,weight=0)
        old=0
        for j in range(1,k):
            N.nodes[s]['demand']=-j
            N.nodes[t]['demand']=j
            cost,fl=nx.network_simplex(N)
            H=cost-old
            old=cost
            R=nx.DiGraph()
            for u,v,attr in N.edges(data=True):
                if not fl[u][v] or 'capacity' not in attr:
                    R.add_edge(u,v,weight=attr['weight'])
                if fl[u][v]:
                    R.add_edge(v,u,weight=-attr['weight'])
            R.add_edge(s,t,weight=H)
            R.add_edge(t,s,weight=-H)
            for v in N:
                R.add_edge(-3,v,weight=0)
            f=nx.single_source_bellman_ford_path_length(R,-3)
            d={v:max(0,f[2*v+1]-f[2*v]) for v in G}
            assert sum(d.values())==j*H-cost
            A=N.copy()
            for v in G:
                A[2*v][2*v+1]['weight']=d[v]
            a=nx.single_source_dijkstra_path_length(A,s)
            assert a[t]==H
            pos={v:min(H,a[2*v]) if v<3*k else H for v in G}
            assert all(pos[v]==0 for v in range(k))
            for u,v in G.edges:
                assert abs(pos[v]-pos[u])<=G[u][v]['w']+d[v]+d[u]
            variation=sum(abs(pos[v]-pos[u]) for u,v in pairwise(range(V)))
            assert variation<=sum(G[u][v]['w'] for u,v in pairwise(range(V)))+2*sum(d.values())
            seen=set(range(k))|set(range(3*k,V))|set(rng.sample(range(k,3*k),k))
            charged=0
            mass=0
            for x in range(k):
                record=0
                prev=x
                for v in range(x+k,V,k):
                    if v not in seen:
                        continue
                    z=max(0,pos[v]-record)
                    r=sum(G[u][u+k]['w'] for u in range(prev,v,k))
                    if 2*r<z:
                        charged+=z
                    record+=z
                    mass+=z
                    prev=v
            assert mass==k*H and charged<=8*sum(d.values())
            cnt['minimum and comparison linkages']+=1


def gap():
    for p in permutations(range(8)):
        inv=[p.index(k) for k in range(8)]
        b,i,j=max((abs(abs(p[x]-p[y])-(y-x)),x,y) for x,y in combinations(range(8),2))
        seq=p
        if abs(p[i]-p[j])>j-i:
            i,j=sorted([p[i],p[j]])
            seq=inv
        lo,hi=sorted([seq[i],seq[j]])
        assert j-i-(hi-lo)==b
        assert sum(x<lo or x>hi for x in seq[i+1:j])>=b
        assert max(sum(x<lo for x in seq[i+1:j]),sum(x>hi for x in seq[i+1:j]))*2>=b
        if p[0]<p[-1]:
            assert max(abs(x-y) for x,y in enumerate(p))<=3*b
        cnt["rank-gap permutations"]+=1

def children():
    for _ in range(100):
        n=5000
        p=list(range(n))
        for i in range(0,n,5):
            r=p[i:i+5]
            rng.shuffle(r)
            p[i:i+5]=r
        for _ in range(50):
            i=rng.randrange(n-1)
            p[i],p[i+1]=p[i+1],p[i]
        for i in (n//2-1,n//2):
            # Cut just one neighborhood around a central division.
            q=p[:2*i]
            q=[x for x in q if x<2*i]
            ranks={a:b for b,a in enumerate(sorted(q))}
            seq=[ranks[x] for x in q]
            d=max(abs(j-x) for j,x in enumerate(seq))
            m=len(seq)//2
            for side in (0,1):
                c=[x for j,x in enumerate(seq) if (j<m)==(x<m)==bool(side)]
                assert len(c)>=m-2*d
                y={x:j for j,x in enumerate(sorted(c))}
                assert all(abs(j-y[x])<=5*d for j,x in enumerate(c))
                cnt["orientation tests"]+=1


if __name__=='__main__':
    gates()
    gap()
    children()
    for k,v in sorted(cnt.items()):
        print(k,v)
