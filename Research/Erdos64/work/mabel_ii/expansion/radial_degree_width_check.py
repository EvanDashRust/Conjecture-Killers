"""Checks for repairing a connected subgraph and the cubic-neighbor budget."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
import random
import networkx as nx

C=Counter()
rng=random.Random(1274)


def repair(T,H):
    J=H.copy()
    Z=H.number_of_edges()
    top=0
    num1=num2=0
    for t in [1,2]:
        for cut in combinations(H,t):
            off=nx.subgraph_view(T,filter_node=lambda v:v not in cut)
            sub=H.subgraph(set(H)-set(cut))
            reps=[min(K) for K in nx.connected_components(sub)]
            for a in reps[1:]:
                route=nx.shortest_path(off,reps[0],a)
                nx.add_path(J,route)
                top=max(top,len(route)-1)
                if t==2:
                    num2+=1
                    continue
                num1+=1
                for mid in route[1:-1]:
                    if mid in H:continue
                    safe=nx.subgraph_view(off,filter_node=lambda v:v!=mid)
                    backup=nx.shortest_path(safe,reps[0],a)
                    nx.add_path(J,backup)
                    top=max(top,len(backup)-1)
                    C["backups through outside sites"]+=1
    assert num1<=2*Z and num2<=2*Z*Z
    assert J.number_of_edges()<=Z+num2*top+num1*top*(top+1)
    for cut in combinations(J,2):
        surv=set(H)-set(cut)
        test=nx.subgraph_view(J,filter_node=lambda v:v not in cut)
        assert surv<=nx.node_connected_component(test,min(surv))
        C["all-site pair losses"]+=1
    C["connected support repairs"]+=1


def degrees():
    for G in [nx.petersen_graph(),nx.heawood_graph(),nx.dodecahedral_graph(),
              nx.tutte_graph()]:
        if any(len(set(G[x])&set(G[y]))>1 for x,y in combinations(G,2)):
            continue
        L=max(sum(G.degree[y]==3 for y in G[x]) for x in G)
        z=sum(G.degree[x]<3 for x in G)
        for t in [1,2,3,5]:
            for _ in range(100):
                bad=set(rng.sample(list(G),t))
                H=G.subgraph(set(G)-bad)
                assert sum(H.degree[x]<3 for x in H)<=z+L*t+t*(t-1)//2
                C["actual cubic-neighbor charges"]+=1


def powers():
    eps=F(1,8)
    for j in range(2,102):
        xi=F(1,4*j)
        k=xi/20
        assert 1-xi+4*k<1-xi/4
        assert 1-3*xi/2+8*k<1-xi/4
        C["high-tail margins"]+=1
    for u in range(1,31):
        J=5*u+2
        for z in range(1,1001):
            lam=F(z-1,2000)
            k=min(eps/(8*(J+1)),(1-2*lam)/2)*F(99,100)
            assert (2*J+1)*k<eps/2
            assert k+2*max(k,lam)<1
            assert max(4*k+lam,8*k)<1-eps
            C["rational exponent margins"]+=1


if __name__=="__main__":
    for n in range(7,23):
        for _ in range(6):
            T=nx.wheel_graph(n)
            for u,v in combinations(range(1,n),2):
                if rng.random()<.04:T.add_edge(u,v)
            H=nx.path_graph(list(range(1,rng.randint(5,n))))
            repair(T,H)
    degrees()
    powers()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
