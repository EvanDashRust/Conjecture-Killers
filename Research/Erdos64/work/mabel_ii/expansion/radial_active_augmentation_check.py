"""Checks for the rooted augmentation and paid intervals."""
from collections import Counter
import random
import networkx as nx

C=Counter()
rng=random.Random(9011)


def case(h):
    # A path from occupied contact 0 to the first terminal h.
    # Each outside string links earlier and later points or a free endpoint.
    c=h+1
    p=h+2
    G=nx.path_graph(h+1)
    q=0

    def append(a,b,w):
        nonlocal q
        values=[a]+[(q,i) for i in range(w)]+[b]
        q+=1
        nx.add_path(G,values)

    append(c,p,5*h)
    append(c,1,1)
    for j in range(h-1):
        append(j,j+2,rng.randint(1,3))
    append(h-1,p,2)
    for _ in range(h//3):
        a,b=rng.sample(list(range(h))+[c,p],2)
        append(a,b,rng.randint(1,18))
    R=nx.DiGraph()
    for a,b in G.edges():
        if a not in {p,h}:R.add_edge((a,1),(b,0),cost=1)
        if b not in {p,h}:R.add_edge((b,1),(a,0),cost=1)
    for v in G:
        if type(v)==int and v<=h:
            R.add_edge((v,1),(v,0),cost=0)
            if v:R.add_edge((v,0),(v-1,1),cost=0)
        else:
            R.add_edge((v,0),(v,1),cost=0)
    trace=nx.shortest_path(R,(c,0),(p,1),weight="cost")
    H=nx.subgraph_view(G,filter_node=lambda v:not (type(v)==int and v<=h))
    out=[]
    time=0
    z=0
    old=None
    for a,b in zip(trace,trace[1:]):
        time+=R[a][b]["cost"]
        if b[0] in H:
            if b[1]:out.append((time,b[0]))
            continue
        if b[1] and a[0]!=b[0]:C["reverse advances"]+=1
        if b[1]:old=b[0]
        elif old is not None and R[a][b]["cost"]:
            assert b[0]>old
            z+=b[0]-old
            old=None
    assert z<=2*h
    C["total old progress bounds"]+=1
    for i,(t,v) in enumerate(out):
        dist=nx.single_source_shortest_path_length(H,v)
        for u,w in out[i+1:]:
            if w in dist:
                assert u-t<=dist[w]
                C["paid distance inequalities"]+=1


def select():
    for _ in range(1000):
        t=0; intervals=[]
        for _ in range(rng.randint(1,100)):
            x=rng.randint(1,500)
            intervals.append((x,t))
            t+=x+rng.randint(0,5)
        take=[]
        for x,p in sorted(intervals,reverse=True):
            if all(abs(u-p)>x+y for y,u in take):
                take.append((x,p))
        assert 6*sum(x for x,_ in take)>=sum(x for x,_ in intervals)
        C["disjoint paid-interval bounds"]+=1


if __name__=="__main__":
    for n in range(3,30):
        for _ in range(9):
            case(n)
    select()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
