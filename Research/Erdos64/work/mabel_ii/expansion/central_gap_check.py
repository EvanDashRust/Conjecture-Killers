"""Longest-path controls for central_gap.md. Python 3.12 with NetworkX."""
import networkx as nx
from collections import Counter
from itertools import combinations
from random import Random

random = Random(830831)
c = Counter()


def interval_cover(records, w):
    if not records:
        return
    total = set().union(*(set(range(i, j+1)) for i,j,s,e in records))
    result = list(records)
    for a in records:
        result.remove(a)
        if any(not any(i<=v<=j for i,j,s,e in result) for v in range(a[0],a[1]+1)):
            result.append(a)
    result.sort()
    for q in (result[::2],result[1::2]):
        assert all(i[1]<j[0] for i,j in zip(q,q[1:]))
        assert sum(x[2] for x in q)<=w
    assert len(total)<=10*w+sum(i[3] for i in records)
    c['exact interval covers']+=1


def test(g, path, options):
    top = len(path)-1
    coord = {u:i for i,u in enumerate(path)}
    labels = set(coord)
    chords = [(coord[x],coord[y]) for x,y in g.edges
              if x in labels and y in labels and abs(coord[x]-coord[y])>1]
    chords = [tuple(sorted(edge)) for edge in chords]
    data=[]
    for z in nx.connected_components(g.subgraph(set(g)-labels)):
        feet=sorted({coord[v] for u in z for v in g[u] if v in labels})
        if len(feet)<2:
            continue
        x,y=feet[0],feet[-1]
        fares = {}
        for i,j in combinations(feet,2):
            k=g.subgraph(set(z)|{path[i],path[j]})
            paths=[q for q in nx.all_simple_paths(k,path[i],path[j]) if len(q)>2]
            fares[i,j] = min(len(p)-1 for p in paths)
            assert 2<=fares[i,j]<=max(len(p)-1 for p in paths)<=j-i
            assert all(top-(j-i)+len(p)-1 in options for p in paths)
            if (i,j)==(x,y):
                rail=min(paths,key=len)
        sigma = y-x-fares[x,y]
        assert len(feet)<=2+sigma//2
        idx = {u:i for i,u in enumerate(rail)}
        inside = set(rail[1:-1])
        mid = {path[f] for f in feet[1:-1]}
        records = {(coord[v],idx[u]) for u in inside for v in g[u] if v in mid}
        keep=set(z)
        for comp in nx.connected_components(g.subgraph(set(z)-inside)):
            labels_hit = sorted({coord[v] for u in comp for v in g[u] if v in mid})
            if labels_hit:
                c['discarded components'] += 1
                k=random.choice(labels_hit)
                records.update((k,idx[v]) for u in comp for v in g[u] if v in inside)
                keep -= comp
        vals = [v-x-j for v,j in records]
        assert len(vals)==len(set(vals))
        assert all(1<=t<sigma for t in vals)
        c['ordered offset records']+=len(vals)
        for u,j in records:
            assert all(u>=v or u-x-j<v-x-k for v,k in records)
        h=g.subgraph(keep|{path[x],path[y]}).copy()
        if h.has_edge(path[x],path[y]):
            h.remove_edge(path[x],path[y])
        assert nx.is_connected(h)
        assert nx.shortest_path_length(h,path[x],path[y])==fares[x,y]
        e=sum(max(0,3-g.degree(v)) for v in z)
        k=sum(max(0,3-int(v in (path[x],path[y]))-h.degree(v)) for v in h)
        assert k<=2+e+len(vals)
        if sigma:
            assert k<=sigma+1+e
        if e<=1 and sigma and y-x>=2*fares[x,y]+1-3*k//2:
            assert y-x<=4*sigma+e
            c['conditional width bills']+=1
        c['component rails']+=1
        data.append((feet,fares,sigma,e))

    for a,b in zip(options,options[1:]):
        w=top-b
        gap=top-a
        if gap<=2*w or top<2*a:
            continue
        c['headroom tests']+=1
        middle = set(range(a,top-a+1))
        covered=set()
        records=[]
        for feet,fares,sigma,e in data:
            if any(j-i-fares[i,j]>=gap for i,j in fares):
                covered.update(set(feet)&middle)
            elif sigma and feet[-1]-feet[0]<=4*sigma+e:
                assert sigma<=w
                records.append((feet[0],feet[-1],sigma,e))
        if len(covered)>=2:
            c['several middle sites']+=1
        if covered:
            assert max(covered)-min(covered)<=w
        for i,j in chords:
            if j-i-1>=gap:
                assert i not in middle and j not in middle
            else:
                assert j-i-1<=w
                records.append((i,j,j-i-1,0))
        interval_cover(records,w)


def scan(g,x,y,limit=8):
    routes=list(nx.all_simple_paths(g,x,y))
    vals=sorted(set(len(p)-1 for p in routes))
    for p in [p for p in routes if len(p)-1==vals[-1]][:limit]:
        c['longest paths']+=1
        test(g,p,vals)


def samples():
    for g in nx.graph_atlas_g():
        if len(g)>=4 and nx.is_biconnected(g) and g.size()<=len(g)+3:
            for s,t in combinations(g,2):
                scan(g,s,t,3)
    for _ in range(420):
        n=random.randrange(9,27)
        g=nx.cycle_graph(n)
        for _ in range(random.randrange(1,7)):
            g.add_edge(*random.sample(range(n),2))
        scan(g,*random.sample(range(n),2))
    for _ in range(500):
        n=random.randrange(12,34)
        g=nx.path_graph(n+1)
        a=random.randint(2,n//3)
        b=n-random.randint(2,n//3)
        tips=sorted(set([a,b]+[random.randint(a,b) for _ in range(3)]))
        arm = list(range(n+1,n+1+random.randint(2,9)))
        nx.add_path(g,arm)
        g.add_edge(arm[0],a)
        g.add_edge(arm[-1],b)
        for u in tips[1:-1]:
            g.add_edge(u,random.choice(arm))
        if len(arm)>4:
            g.add_edge(arm[0],arm[-2])
        scan(g,0,n)
    for j in range(6,30):
        # A crossing component meeting an interval of the middle.
        n=4*j
        for delta in range(4):
            g=nx.path_graph(n+1)
            x=n+1
            g.add_edge(x,0)
            g.add_edge(x,n)
            stem=list(range(x,x+2*j-3-delta))
            nx.add_path(g,stem)
            g.add_edge(stem[-1],2*j)
            g.add_edge(stem[-1],2*j+2)
            scan(g,0,n)
            # A middle pair served by different components.
            g=nx.path_graph(n+1)
            for k in range(2):
                z=n+1+k*3*j
                arm=list(range(z,z+2*j-4-delta))
                nx.add_path(g,arm)
                g.add_edge(arm[0],0)
                g.add_edge(arm[0],n)
                g.add_edge(arm[-1],2*j+k)
            scan(g,0,n)


if __name__=='__main__':
    assert __debug__
    samples()
    for s in range(1,300):
        for e in (0,1):
            assert 2*s-1+3*(s+1+e)//2<=4*s+e
            c['integer span checks']+=1
    for k,v in sorted(c.items()):
        print(k,v)
