"""Independent geometry tests for the exterior extension.
Small examples need not satisfy degree, numerical comparison or price hypotheses.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
import json
import networkx as nx

from check_separator import prices


def ear_cover(g, path):
    """Return greedy covering margins for a path on a 2-connected graph."""
    n = len(path)-1
    pos = {x:i for i,x in enumerate(path)}
    ears = [(i,j,[x,y]) for i,x in enumerate(path) for j,y in enumerate(path)
            if j>i+1 and g.has_edge(x,y)]
    for c in nx.connected_components(g.subgraph(set(g)-set(path))):
        contacts = sorted(pos[v] for v in nx.node_boundary(g,c))
        a,b = contacts[0],contacts[-1]
        assert a<b
        core = g.subgraph(c | {path[a],path[b]}).copy()
        if core.has_edge(path[a],path[b]):
            core.remove_edge(path[a],path[b])
        ears.append((a,b,nx.shortest_path(core,path[a],path[b])))
    chosen = []
    r=0
    while r<n:
        l,r0,via = max((e for e in ears if e[0] < max(1,r)),key=lambda e:e[1])
        assert r0>r
        chosen.append((l,r0,via))
        r=r0
    if len(chosen)==1:
        links=[(0,n)]
    else:
        links=[(chosen[0][0],chosen[1][0]),(chosen[-2][1],chosen[-1][1])]
        links.extend((chosen[j][1],chosen[j+2][0]) for j in range(len(chosen)-2))
    h = nx.Graph()
    for _,_,via in chosen:
        nx.add_path(h,via)
    for i,j in links:
        assert i<=j
        nx.add_path(h,path[i:j+1])
    assert nx.is_connected(h) and all(k==2 for _,k in h.degree)
    assert len(h) >= len(chosen)
    return len(chosen), sum(i==j for i,j in links)


def hull_check(c, inc, counts):
    links = [p for x,y in combinations(inc,2) for p in prices(c,inc,x,y)]
    hull = set(v for p in links for v in p[1:-1])
    assert nx.is_connected(c.subgraph(hull))
    assert set.union(*inc.values()) <= hull
    for group in nx.connected_components(c.subgraph(set(c)-hull)):
        assert len(nx.node_boundary(c,group))==1
        counts["hanging"] += 1
    j=max(map(len,links))-1
    for mask in range(1,1<<(len(inc)-1)):
        f=c.subgraph(hull).copy()
        for index, endpoints in enumerate(inc.values()):
            label=-1-((mask>>index)&1)
            f.add_edges_from((label,v) for v in endpoints)
        f.add_edge(-1,-2)
        assert nx.is_biconnected(f)
        assert max(len(p)-1 for p in nx.all_simple_paths(f,-1,-2))<=j
        assert max(map(len,nx.simple_cycles(f)))<=2*j
        counts["hull_splits"]+=1


def check_small():
    counts=Counter()
    rng=Random(6447)
    for g in nx.graph_atlas_g():
        if not 2<=len(g)<=7 or not nx.is_connected(g):
            continue
        if len(g)<=6:
            inc={i: set(rng.sample(list(g),rng.randrange(1,min(3,len(g))+1)))
                 for i in range(-rng.randrange(2,6),0)}
            hull_check(g,inc,counts)
        if len(g)<3 or not nx.is_biconnected(g):
            continue
        circ=max(map(len,nx.simple_cycles(g)))
        for x,y in combinations(g,2):
            variants = list(nx.all_simple_paths(g,x,y))
            path = max(variants,key=len)
            if len(path)<=2:
                continue
            chain,coincident = ear_cover(g,path)
            assert chain<=circ and len(path)-1<=circ*chain
            counts["ear_covers"]+=1
            counts["consecutive_joints"]+=coincident
            counts["several_ears"]+=chain>1
    for n in range(2,18):
        g=nx.path_graph(2*n+1)
        g.add_edges_from((i,i+3) for i in range(0,2*n-2))
        if nx.is_biconnected(g):
            k,_=ear_cover(g,list(range(len(g))))
            counts["long"]+= k>3
    assert counts["several_ears"] and counts["consecutive_joints"] and counts["long"]
    print("hulls and span chains",json.dumps(counts,sort_keys=True))


def check_charges():
    # Long arms at one block or site. Each group contains at most two names,
    # each with its own least cost. Test the selection by REAL names.
    counts=Counter()
    choices = [{0:1},{1:1},{2:2},{0:6},{1:4},{1:7,2:1},{0:3,1:5},{0:1,2:2}]
    for row in product(choices,repeat=5):
        long_arms = {i:max(a,key=a.get) for i,a in enumerate(row) if max(a.values())>2}
        bad = set()
        for i,x in long_arms.items():
            if not any(y!=x and d<=row[i][x] for j,a in enumerate(row)
                       if j!=i for y,d in a.items()):
                bad.add(i)
        short_names = set().union(*(set(a) for i,a in enumerate(row) if i not in long_arms))
        bad_names = set().union(*(set(row[i]) for i in bad))
        assert not bad or len(short_names)<=1
        # The last bad projection contains <= 2 names. All earlier bad
        # projections use only the maximizer of the last one.
        assert len(bad_names)<=2
        counts["rows"]+=1
        counts["bad_projections"]+=len(bad)
        counts["unpaid_names"]+=len(bad_names)
    print("arm charges",json.dumps(counts,sort_keys=True))


def check_near():
    # A path Q and arbitrary old-label incidence graphs. Distances, the
    # numerical tree and assigned occurrences are independently recomputed.
    rng=Random(8061)
    counts=Counter()
    # Every active name here has a close internal anchor. The minimum
    # over distinct old labels stays large even with many such anchors.
    for gap in range(12,33):
        d=6*gap
        v=nx.path_graph(d+1)
        labels={0,d}
        anchors=[]
        for i in range(1,6):
            j=gap*i
            labels.add(-i)
            anchors.append(j)
            nx.add_path(v,[-i,d+i,j])
        expected=gap+2
        D=min(nx.shortest_path_length(v.subgraph(set(v)-labels|{a,b}),a,b)
              for a,b in combinations(sorted(labels),2))
        assert D==expected and 4*2<D
        assert min(abs(i-j) for i,j in combinations(anchors,2))*2>=D
        counts["all_near_families"]+=1
        counts["all_near_names"]+=len(anchors)
    for _ in range(220):
        d=rng.randrange(9,26)
        g=nx.path_graph(d+1)
        L={0,d}
        n=d+1
        names=[]
        for i in range(rng.randrange(2,7)):
            idx=n
            n+=1
            L.add(idx)
            names.append(idx)
        groups=[]
        for i in range(rng.randrange(1,5)):
            # A private hub with two Q sites and several off-Q labels.
            a,b=sorted(rng.sample(range(1,d),2))
            v=n
            n+=1
            sel=rng.sample(names, rng.randrange(1,len(names)+1))
            G = {v}
            for u in [a,b,*sel]:
                # Each terminal attachment has an arbitrary private length.
                r=(b-a+1)//2 if u in (a,b) else rng.randrange(1,13)
                tail=[u,*range(n,n+r-1),v]
                n+=r-1
                G.update(tail[1:])
                nx.add_path(g,tail)
            groups.append((a,b,G,sel))
        cover = {x for _,_,_,sel in groups for x in sel}
        D=min(nx.shortest_path_length(g.subgraph(set(g)-L|{x,y}),x,y)
              for x,y in combinations(sorted(cover|{0,d}),2))
        active = {i:{a,b} for i,(a,b,_,_) in enumerate(groups)}
        assigned = {}
        for x in sorted(cover):
            i=rng.choice([j for j,r in enumerate(groups) if x in r[3]])
            active[i].add(x)
            assigned[x]=i
        anchors=[]
        m=0
        for i,(a,b,G,sel) in enumerate(groups):
            test=nx.Graph()
            for x,y in combinations(active[i],2):
                w=nx.shortest_path_length(g.subgraph(G|{x,y}),x,y)
                test.add_edge(x,y,weight=w)
            m+=nx.minimum_spanning_tree(test).size(weight="weight")
            for x in active[i]-{a,b}:
                k=min((a,b),key=lambda y:test[x][y]["weight"])
                if 4*test[x][k]["weight"] < D:
                    anchors.append(k)
        assert all(2*abs(x-y)>=D for x,y in combinations(anchors,2))
        assert len(cover)*D <= D+2*d+8*m
        counts["instances"]+=1
        counts["near"]+=len(anchors)
        counts["far"]+=len(cover)-len(anchors)
        counts["shared"]+=sum(len(row[3]) for row in groups)-len(cover)
    assert counts["near"] and counts["shared"]
    print("old-label charges",json.dumps(counts,sort_keys=True))


if __name__=="__main__":
    check_small()
    check_charges()
    check_near()
