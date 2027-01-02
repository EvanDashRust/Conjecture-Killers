"""Finite regression controls for sparse arms, label lists and scale descent."""
from collections import Counter, defaultdict
from itertools import combinations, product
import random

import networkx as nx

rng = random.Random(258017)
C = Counter()


def bend(G, prefix, last, path, Q, spoke):
    """Repair then stop a unit residual augmentation at its first label."""
    x, v = prefix[0], prefix[-1]
    w = spoke
    H = G.copy()
    trace0 = [last]+prefix+[w]
    J = nx.path_graph(trace0)
    for bad in prefix:
        test = nx.subgraph_view(H, filter_node=lambda q:q != bad)
        repair = nx.shortest_path(test, last, w)
        nx.add_path(J, repair)
        C["single-deletion repairs"] += 1
    orig_edge = (v,w)
    J.remove_edge(*orig_edge)
    s = ("source",x)
    nx.add_path(J,[v,s,w])
    # Explicit vertex splitting. The initial flow runs from the new point
    # through v back to x, in reverse order along the prescribed prefix.
    K = nx.DiGraph()
    for a in J:
        K.add_edge((a,0),(a,1),capacity=1)
    for a,b in J.edges:
        K.add_edge((a,1),(b,0),capacity=5)
        K.add_edge((b,1),(a,0),capacity=5)
    t = ("sink",x)
    for a in path:
        if a in J:
            K.add_edge((a,1),t,capacity=5)
    start = (s,1)
    base = [start]
    for a in reversed(prefix):
        base += [(a,0),(a,1)]
    base += [t]
    active = Counter(zip(base,base[1:]))
    R = nx.DiGraph()
    for a,b,e in K.edges(data=True):
        if e["capacity"]>active[a,b]: R.add_edge(a,b)
        if active[a,b]: R.add_edge(b,a)
    route = nx.shortest_path(R,start,t)
    old = set(path)-Q-{x}
    j = next(j for j,a in enumerate(route) if a[0] in old|Q)
    q = route[j][0]
    assert q in Q and route[j][1]==0
    chosen = route[:j+1]+[(q,1),t]
    entered = {a[0] for a in chosen[1:-1]}-{q}
    for a,b in zip(chosen,chosen[1:]):
        if a!= (q,1) and not K.has_edge(a,b):
            assert active[b,a]
            active[b,a] -= 1
            C["reversed flow arcs"] += 1
        else: active[a,b] += 1
    F = nx.DiGraph((a,b) for (a,b),c in active.items() if c>0)
    arms=[]
    for _ in range(2):
        seq = nx.shortest_path(F,start,t)
        F.remove_edges_from(zip(seq, seq[1:]))
        arms.append([a for a,b in seq[1:-1] if b])
    a,b = arms
    finished = a[::-1]+b
    if finished[0]!=x: finished.reverse()
    assert finished[0]==x and finished[-1]==q
    assert nx.is_simple_path(G,finished)
    assert not set(finished[1:-1]) & (set(path)|Q)
    assert any({a,b}=={v,w} for a,b in zip(finished,finished[1:]))
    assert set(finished[:-1])<=entered|set(prefix)|{w}
    C["marked arm augmentations"] += 1
    return entered|set(prefix)|{w}


def repair():
    for _ in range(150):
        block=7
        P=list(range(3*block+4))
        Q=set(range(50,53))
        G=nx.path_graph(P)
        examples = []
        for i in range(block):
            x=3*i+1
            m=rng.randrange(1,6)
            prefix=[x]+[(i,t) for t in range(m)]
            v=prefix[-1]
            w=(i,"spoke")
            q=rng.choice(sorted(Q))
            nx.add_path(G,prefix+[w])
            # In one orientation the second approach must reverse flow.
            if m>=2 and rng.randrange(2)==0:
                p=rng.randrange(m)
                G.add_edge(prefix[p],w)
                nx.add_path(G,[v,(i,"other"),q])
            else:
                nx.add_path(G,[w,(i,"other"),q])
            G.add_edge(q,x+1)
            examples.append((prefix,x+1,w))
        touched=set()
        for pref,last,w in examples:
            used=bend(G,pref,last,P,Q,w)
            assert not touched & used
            touched |= used
            C["private pre-stop traces"] += 1


def cells(records):
    if not records:
        return []
    cur=-1; hits=[]
    for x,y in sorted(records,key=lambda e:max(e)):
        if min(x,y)>cur:
            cur=max(x,y)-1
            hits.append(cur)
    groups=[]
    def recurse(hits,rs,depth):
        if not rs: return
        j=len(hits)//2
        b=hits[j]
        one=[p for p in rs if min(p)<=b<max(p)]
        groups.append((depth,b,one))
        recurse(hits[:j],[p for p in rs if max(p)<=b],depth+1)
        recurse(hits[j+1:],[p for p in rs if min(p)>b],depth+1)
    recurse(hits,list(records),0)
    assert sorted(p for _,_,r in groups for p in r)==sorted(records)
    return groups


def axis():
    for _ in range(600):
        m=rng.randrange(22,150)
        order=list(range(m))
        labels=set(rng.sample(order,rng.randrange(2,10)))
        stations=rng.sample(sorted(set(order)-labels),rng.randrange(5,m-len(labels)))
        edges=[(i,rng.choice(sorted(labels))) for i in stations]
        costs={p:rng.randrange(2,5) for p in edges}
        G=nx.path_graph(order)
        arms={}
        for x,y in edges:
            arm=[x]+[(x,y,j) for j in range(costs[x,y]-1)]+[y]
            arms[x,y]=arm
            nx.add_path(G,arm)
        for depth,b,rs in cells(edges):
            C["median hitting-edge cells"]+=1
            for sign in [1,-1]:
                pick=sorted([p for p in rs if (p[0]-p[1])*sign<0],
                            key=lambda p:sign*p[0])
                groups=defaultdict(list)
                ranks={}
                for x,y in pick:
                    r=1+max([r for h,r in ranks.items() if h*sign<y*sign]+[0])
                    ranks[y]=r
                    groups[r].append((x,y))
                for arr in groups.values():
                    s=[sign*(x-y) for x,y in arr]
                    assert all(i<j for i,j in zip(s,s[1:]))
                    for i,j in combinations(range(len(arr)),2):
                        x,y=arr[i]; u,v=arr[j]
                        dist=s[j]-s[i]
                        assert dist==abs(x-u)+abs(y-v)
                        rail=[] if y==v else list(range(y-sign,v-sign,-sign))
                        cycle=arms[x,y]+rail+arms[u,v][-2::-1]+list(range(u-sign,x-sign,-sign))
                        assert cycle[-1]==cycle[0]
                        assert nx.is_simple_path(G,cycle[:-1])
                        assert G.has_edge(cycle[-2],cycle[-1])
                        assert len(cycle)-1==dist+costs[x,y]+costs[u,v]
                        C["physical two-rail cycles"]+=1
                        if y==v:C["repeated labels"]+=1
                        else:C["reversed label pairs"]+=1

def dyadic(x):
    return x>=2 and not (x & (x-1))


def certificate():
    menus=[{x} for x in range(1,13)]+[{x,x+1} for x in range(1,11)]
    for g in range(1,30):
        for a,b in product(menus,repeat=2):
            if any(dyadic(i+j+g) for i in a for j in b): continue
            c={i for i in a if any(dyadic(i+j) for j in a)}
            d={i for i in b if any(dyadic(i+j) for j in b)}
            assert c.isdisjoint({i+g for i in d})
            C["price image separation tests"] +=1


def scales():
    for ai in range(1,21):
        for xi in range(1,21):
            j=8*ai+10
            eta=min(1/20,(xi/100)/(4*j))/2
            beta=eta/15
            assert (1-eta)**j>1-xi/400
            assert (1-eta)**j*(1-beta)>.5
            assert 1-9*beta>3*beta and eta>2*beta
            C["descent scale margins"]+=1


if __name__=="__main__":
    repair()
    axis()
    certificate()
    scales()
    assert C["reversed flow arcs"] and C["repeated labels"] and C["reversed label pairs"]
    for key in sorted(C): print(key,C[key])
    print("All checks passed")
