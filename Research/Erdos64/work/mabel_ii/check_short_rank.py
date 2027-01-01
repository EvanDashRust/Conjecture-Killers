"""Independent min-cost networks, distance certificates, and level payments."""
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations
from random import Random

import networkx as nx


rng=Random(735934)
stats=Counter()


def expand(g):
    n=len(g)
    masks=[sum(1<<j for j in g[i]) for i in range(n)]
    top=(1,1)
    for mask in range(1,1<<n):
        r=mask.bit_count()
        if 2*r>n:
            continue
        b=0
        for i in range(n):
            if (mask>>i)&1:
                b|=masks[i]
        s=(b&~mask).bit_count()
        assert s
        if s*top[0]<r*top[1]:
            top=r,s
    return Fr(*top)


def network(dg,src,dst,k):
    flow=nx.DiGraph()
    for i in dg:
        flow.add_edge(2*i,2*i+1,capacity=1,weight=1)
    for i,j in dg.edges:
        flow.add_edge(2*i+1,2*j,capacity=k+1,weight=0)
    flow.add_node(-1,demand=-k)
    flow.add_node(-2,demand=k)
    for i in src:
        flow.add_edge(-1,2*i,capacity=k+1,weight=0)
    for i in dst:
        flow.add_edge(2*i+1,-2,capacity=k+1,weight=0)
    try:
        val,used=nx.network_simplex(flow)
    except nx.NetworkXUnfeasible:
        return None
    residual=nx.DiGraph()
    for i,j,arc in flow.edges(data=True):
        if used[i][j]:
            residual.add_edge(j,i,weight=-arc["weight"])
        if used[i][j]<arc["capacity"]:
            residual.add_edge(i,j,weight=arc["weight"])
    for i in flow:
        residual.add_edge(-3,i,weight=0)
    pi=nx.single_source_bellman_ford_path_length(residual,-3)
    y={i:max(0,pi[2*i+1]-pi[2*i]-1) for i in dg}
    assert k*(pi[-2]-pi[-1])==val+sum(y.values())
    # Reconstruct literal paths from the independent minimum-cost solution.
    interior=set()
    for x,hit in used[-1].items():
        if not hit:
            continue
        path=[]
        while x!=-2:
            assert x%2==0 and x//2 not in interior and used[x][x+1]==1
            path.append(x//2)
            interior.add(x//2)
            x=next(j for j,num in used[x+1].items() if num)
        assert path[0] in src and path[-1] in dst and nx.is_simple_path(dg,path)
        stats["disjoint paths"]+=1
    assert len(interior)==val
    return val,y


def distance(dg,source,durations,reverse=False):
    adj=dg.reverse() if reverse else dg
    dis={v:0 for v in source}
    fringe=set(source)
    while fringe:
        u=min(fringe,key=dis.get)
        fringe.remove(u)
        for v in adj[u]:
            d=dis[u]+durations[u]
            if d<dis.get(v,10**9):
                dis[v]=d
                fringe.add(v)
    return {v:dis.get(v,10**9) for v in dg}


def payments(dg,src,dst,y,k,n,t,f,exact=None):
    ell={v:1+y[v] for v in dg}
    left=distance(dg,src,ell)
    right=distance(dg,dst,ell,True)
    h=min(left[v]+ell[v] for v in dst)
    assert h==min(right[v]+ell[v] for v in src)
    answer=k*h-sum(y.values())
    if exact is not None:
        assert answer==exact
    cut=next((i for i in range(h) if sum(v<n and left[v]+ell[v]<=i for v in dg)>n//2),h)
    stats["two directions"]+=cut<h
    loads=defaultdict(list)
    cost=Fr()
    for dis,until in ((left,cut),(right,h-cut)):
        ordinary=sorted([v for v in dg if v<n],key=lambda v:dis[v]+ell[v])
        index={v:j+1 for j,v in enumerate(ordinary)}
        for i in range(until):
            active={v for v in dg if dis[v]<=i<dis[v]+ell[v]}
            r=sum(dis[v]+ell[v]<=i for v in ordinary)
            assert 2*r<=n and len(active)>=k and len(active)>=r/t-f
            value=Fr(k,len(active))
            for v in active:
                loads[v].append(value)
                if v<n and dis[v]+ell[v]==i+1:
                    j=index[v]
                    assert j<=(t+1)*len(active)+t*f
                    shifted=j-int(2*t*f)
                    if shifted>0:
                        assert value<=k*((2 if f else 1)*t+1)/shifted
                if v<n and (i+1==until or dis[v]+ell[v]==i+1):
                    cost+=value
            stats["levels"]+=1
    q=sum(v>=n for v in dg)
    assert all(len(paid)<=ell[v] for v,paid in loads.items())
    for v,paid in loads.items():
        assert sum(paid)-y[v]<=min(paid)
    assert answer<=q+cost
    limit=4*t*f+2*k+2*sum(min(1,k*((2 if f else 1)*t+1)/j) for j in range(1,n+1))
    assert cost<=limit
    stats["level certificates"]+=1


def trial(g,t):
    n=len(g)
    f=rng.choice([0,0,0,1,1,2])
    q=rng.randrange(6)
    dg=g.to_directed()
    dg.remove_nodes_from(rng.sample(range(n),f))
    dg.add_nodes_from(range(n,n+q))
    for v in tuple(dg):
        for w in tuple(dg):
            if v!=w and max(v,w)>=n and rng.randrange(3)==0:
                dg.add_edge(v,w)
    m=len(dg)
    k=rng.randint(1,min(4,m//2))
    starts=rng.sample(list(dg),rng.randint(k,min(k+1,m//2)))
    ends=rng.sample(sorted(set(dg)-set(starts)),k)
    out=network(dg,starts,ends,k)
    if out is None:
        stats["infeasible"]+=1
        return
    cost,y=out
    stats["feasible networks"]+=1
    stats["positive tolls"]+=any(y.values())
    stats["damaged cores"]+=f>0
    payments(dg,starts,ends,y,k,n,t,f,cost)
    y={v:rng.randrange(20) for v in dg}
    payments(dg,starts,ends,y,k,n,t,f)


if __name__=="__main__":
    for g in nx.graph_atlas_g():
        if len(g)<4 or not nx.is_connected(g):
            continue
        t=expand(g)
        for _ in range(5):
            trial(g,t)
    assert stats["positive tolls"] and stats["two directions"]
    for x,y in sorted(stats.items()):
        print(x,y)
