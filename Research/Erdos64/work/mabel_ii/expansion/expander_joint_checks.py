"""Controls for the simultaneous expander and forbidden-color arguments.

Run with python -B expander_joint_checks.py and NetworkX.
"""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def colored_returns():
    rng=Random(397428)
    count=Counter()
    for size in (9,17,23,31,39):
        # Every color is a matching. Reuse the same real site across
        # that matching, so erasure in the physical connector is needed.
        G=nx.complete_graph(size)
        forbidden={}
        H=nx.Graph()
        for x in G:
            forbidden[x]=set(rng.sample(range(size),size//5))
        for a,b in list(G.edges):
            color=(a+b)%size
            if color in forbidden[a]|forbidden[b]:
                G.remove_edge(a,b)
                continue
            G[a][b]["name"]=color
            for s in (a,b):
                nx.add_path(H,[("core",s),("arm",s,color),("z",color)])
        for i in G:
            G0=G.copy()
            G0.remove_node(i)
            G0.remove_edges_from([(u,v) for u,v,val in G0.edges(data="name")
                                   if val in forbidden[i]])
            if G0 and not nx.is_connected(G0):
                continue
            if G.degree(i)<2:
                continue
            assert len({G[i][j]["name"] for j in G[i]})==G.degree(i)
            for it in range(35):
                s,t=rng.sample(list(G[i]),2)
                mid=nx.shortest_path(G0,s,t)
                if it%3==0:
                    # Extend by an excursion, permitting a repeated hub
                    # to verify that no rainbow assumption is needed.
                    aux=next(iter(G0[s]))
                    mid=[s,aux]+mid
                walk=[i]+mid+[i]
                colors=[G[u][v]["name"] for u,v in zip(walk,walk[1:])]
                assert not forbidden[i].intersection(colors)
                assert colors[0]!=colors[-1]
                connector=[("z",colors[0])]
                for k,v in enumerate(mid):
                    connector+= [("arm",v,colors[k]),("core",v),
                                 ("arm",v,colors[k+1]),("z",colors[k+1])]
                assert all(H.has_edge(a,b) for a,b in zip(connector,connector[1:]))
                # Chronological loop erasure on the actual sites.
                path=[]
                for node in connector:
                    if node in path:
                        path=path[:path.index(node)+1]
                    else:
                        path.append(node)
                assert path[0]==connector[0] and path[-1]==connector[-1]
                assert nx.is_simple_path(H,path)
                assert not any(node[0] in ("arm","core") and node[1]==i for node in path)
                arms=[("arm",i,colors[0])] + path + [("arm",i,colors[-1])]
                assert nx.is_simple_path(H,arms)
                count["returns"]+=1
                count["repeated names"]+=len(set(colors))<len(colors)
                count["erasures"]+=len(path)<len(connector)
    print("Colored physical returns",dict(count))


def density():
    # Find the densest normalized induced graph exactly at kappa=1/4
    # by comparing fourth powers of edge counts.
    rng=Random(266122)
    count=Counter()
    for n in range(5,12):
        for _ in range(10):
            G=nx.gnp_random_graph(n,.65,seed=rng)
            if not G.edges:
                continue
            best=None
            for j in range(2,n+1):
                for row in combinations(G,j):
                    s=set(row)
                    e=sum(a in s and b in s for a,b in G.edges)
                    if not best or e**4 * len(best[0])**5 > best[1]**4 * j**5:
                        best=(s,e)
            W,M=best
            m=len(W)
            J=G.subgraph(W)
            assert min(d for _,d in J.degree)*m>=M
            for j in range(1,m//2+1):
                for row in combinations(W,j):
                    cut=nx.cut_size(J,row)
                    # cut >= ((1-2**(-1/4)) * (M/m) * j) > (M/m) * j / 7.
                    assert 7*cut*m > M*j
                    count["cuts"]+=1
            count["maximizers"]+=1
    print("Induced expansion margins",dict(count))


def overlap():
    # Check repeated-label thinning via pairing by colors and the
    # crude two-color choice in the incidence count.
    rng=Random(140360)
    stats=Counter()
    for _ in range(140):
        n=rng.randint(3,12)
        arcs=[]
        for i in range(n):
            for j in range(rng.randint(1,n)):
                arcs.append((i,rng.choice([x for x in range(n) if x!=i])))
        keep=max(sum(((m>>i)&1) and not (m>>j)&1 for i,j in arcs)
                 for m in range(1<<n))
        assert 4*keep>=len(arcs)
        stats["orientations"]+=1
        stats["witness arcs"]+=len(arcs)
    print("Incidence choices",dict(stats))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    colored_returns()
    density()
    overlap()
