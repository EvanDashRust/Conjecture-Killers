"""Finite controls for the independent finite-test expansion route.

Run python -B expander_chain_checks.py with NetworkX. The graph fixtures
test the order-free combinatorics, not the conjecture or limiting estimates.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random
from math import ceil,log
import networkx as nx


def theta(g,x,y):
    net = nx.DiGraph()
    for v in g:
        if v not in (x,y):
            net.add_edge((v,0),(v,1),capacity=1,weight=0)
    for a,b,c in g.edges(data="cost"):
        for v,w in ((a,b),(b,a)):
            if v!=y and w!=x:
                net.add_edge((v,1),(w,0),capacity=1,weight=c)
    net.nodes[x,1]["demand"]=-3
    net.nodes[y,0]["demand"]=3
    cost,f=nx.network_simplex(net)
    routes=[]
    for e in f[x,1]:
        if not f[x,1][e]:
            continue
        r=[x,e[0]]
        while r[-1]!=y:
            j=(r[-1],1)
            r.append(next(v[0] for v,q in f[j].items() if q))
        routes.append(r)
    assert len(routes)==3
    assert sum(nx.path_weight(g,l,"cost") for l in routes)==cost
    assert not any(set(a[1:-1]) & set(b[1:-1]) for a,b in combinations(routes,2))
    return routes


def rail_check(g,x,y,stats):
    def length(path):
        return nx.path_weight(g,path,"cost")
    p=nx.shortest_path(g,x,y,weight="cost")
    t=theta(g,x,y)
    stats["pairs"]+=1
    index={v:(i,j) for i,path in enumerate(t) for j,v in enumerate(path)
           if v!=x and v!=y}
    cuts=[j for j,v in enumerate(p) if v in index or v in (x,y)]
    chords={(i,j):[] for i,j in combinations(range(3),2)}
    for s,z in zip(cuts,cuts[1:]):
        a,b=p[s],p[z]
        if a==x and b==y:
            assert length(p) in [length(l) for l in t]
            continue
        i,ia=index[a] if a!=x else (index[b][0],0)
        j,jb=index[b] if b!=y else (i,len(t[i])-1)
        if i==j:
            lo,hi=sorted((ia,jb))
            assert length(t[i][lo:hi+1])==length(p[s:z+1])
            stats["mono"]+=1
            continue
        route=p[s:z+1]
        if i>j:
            i,j=j,i
            ia,jb=jb,ia
            route=route[::-1]
        # The exact K4 decomposition at this single rung.
        lengths=[length(t[i][:ia+1]),length(t[i][ia:]),
                 length(t[j][:jb+1]),length(t[j][jb:]),length(t[3-i-j]),length(route)]
        triples=((0,1,4),(2,3,4),(0,2,5),(1,3,5))
        for h in range(6):
            pairs=[set(row) for row in triples if h in row]
            cycles=sum(sum(lengths[r] for r in row) for row in pairs)
            assert cycles-sum(lengths[r] for r in pairs[0]^pairs[1])==2*lengths[h]
            stats["K4"]+=1
        chords[i,j].append((ia,jb,route))
        stats["transitions"]+=1
    for (i,j),rows in chords.items():
        rows.sort()
        for (a,b,r),(c,d,s) in combinations(rows,2):
            if a<c and d<b:
                assert length(t[i][a:c+1])+length(t[j][d:b+1]) <= length(r)+length(s)
                stats["inversions"]+=1
        # A monotone list picked by an arbitrary left-to-right scan.
        monotone=[]
        for row in rows:
            if not monotone or (monotone[-1][0] < row[0] and monotone[-1][1] < row[1]):
                monotone.append(row)
        packages=[monotone[i:i+3] for i in range(0,len(monotone)-2,3)]
        if not packages:
            continue
        def cost(a,b):
            path=[]
            cursor=0
            for pk in packages:
                x0,y0,r=pk[a]
                x1,y1,s=pk[b]
                path.extend(t[i][cursor:x0])
                path.extend(r[:-1])
                path.extend(t[j][y0:y1])
                path.extend(s[::-1][:-1])
                cursor=x1
            path.extend(t[i][cursor:])
            full=path+t[3-i-j][-2::-1]
            assert full[0]==full[-1] and len(set(full))==len(full)-1
            return length(full)
        base=length(t[i])+length(t[3-i-j])
        assert cost(0,1)+cost(1,2)-cost(0,2)-base==2*sum(length(pk[1][2]) for pk in packages)
        stats["simultaneous triples"]+=len(packages)


def test_rails():
    stats=Counter()
    rng=Random(881456)
    for g in nx.graph_atlas_g():
        if 4<=len(g)<=6 and nx.node_connectivity(g)>=3:
            for _ in range(3):
                for a,b in g.edges:
                    g[a][b]["cost"]=rng.randrange(1,100)
                for a,b in combinations(g,2):
                    rail_check(g,a,b,stats)
    # Three rails with unique through cut sets. The cheap geodesic
    # alternates between the two front rails through many true rungs.
    for n in range(3,41):
        g=nx.Graph()
        x,y=-1,3*n
        for k in range(3):
            path=[x]+[3*i+k for i in range(n)]+[y]
            for i,(a,b) in enumerate(zip(path,path[1:])):
                g.add_edge(a,b,cost=1 if k==i%2 else 30)
        for i in range(n):
            for a,b in combinations(range(3*i,3*i+3),2):
                g.add_edge(a,b,cost=1 if b%3==1 else 30)
        rail_check(g,x,y,stats)
    assert stats["simultaneous triples"]>100
    print("Weighted rail tests",dict(stats))


def test_shield():
    stats=Counter()
    for n in range(5,12):
        for g in [nx.complete_graph(n),nx.wheel_graph(n),
                  nx.circulant_graph(n,[1,2])]:
            k=2
            if nx.node_connectivity(g)<3:
                continue
            giants={D:max(nx.connected_components(nx.restricted_view(g,D,[])),key=len)
                    for r in range(k+1) for D in combinations(g,r)}
            assert all(2*len(C)>n for C in giants.values())
            for root in g:
                current=set()
                old=0
                for x in nx.bfs_tree(g,root):
                    current.add(x)
                    options=[D for D,C in giants.items() if not C&current]
                    rank=min([len(d) for d in options]+[k+1])
                    assert old<=rank<=old+1
                    old=rank
                    if rank!=k:
                        continue
                    cut=set(next(d for d in options if len(d)==k))
                    C=giants[tuple(sorted(cut))]
                    outside=set(g)-C
                    assert current <= outside
                    for v in cut:
                        assert nx.has_path(g.subgraph(outside),root,v)
                        stats["visible gates"]+=1
                    # Every successful suffix ends in C and missed the
                    # part of the separator outside this protected tree.
                    path=nx.shortest_path(g,root,next(iter(C)))
                    last=max(i for i,w in enumerate(path) if w in outside)
                    assert set(path[last+1:])<=C
                    stats["prefixes"]+=1
                    break
                else:
                    raise AssertionError("rank skipped")
    print("Rank prefix controls",dict(stats))


def test_sums():
    rng=Random(374)
    cases=0
    for k in range(1,8):
        for h in range(1,15):
            S={0}
            # Each current pair has virtual difference exactly h.
            while not any(s+h in S for s in S):
                v=rng.randrange(50,150)
                offers=[v,v+h]
                gain,step=max((len({s+j for s in S}-S),j) for j in offers)
                assert 2*gain>=len(S)
                S|={s+step for s in S}
            offsets=[(rng.randrange(-100,100),rng.randrange(20,200)) for _ in range(h*h*2+1)]
            groups=0
            while len(offsets)>=h*h:
                pos={(0,0):0}
                a=b=0
                for j,(c,d) in enumerate(offsets,start=1):
                    a,b=(a+c)%h,(b+d)%h
                    if (a,b) in pos:
                        i=pos[a,b]
                        break
                    pos[a,b]=j
                assert sum(x for x,_ in offsets[i:j])%h==0
                assert sum(y for _,y in offsets[i:j])%h==0
                del offsets[i:j]
                groups+=1
            assert groups
            cases+=1
    print("Signed difference and offset batches",cases)


def test_scales():
    count=0
    for i in range(1,500):
        gamma=Q(1,2)+Q(i,1000)
        theta=(gamma+Q(1,2))/2
        c=(1-theta+Q(1,2))/2
        y=theta
        while y<1:
            x=c*y
            assert 2*x<y
            assert 1+gamma-3*x>0
            lo=max(1-y,x)
            hi=1+gamma+y-3*x-theta
            assert hi>lo
            b=(hi+lo)/2
            eps=min(Q(1,20),(b-1+y)/(2*b),(hi-b)/(2*b))
            assert b*(1-eps/20)>1-y
            assert b*(1+eps)<hi
            count+=1
            y=theta+x
        assert count<1000000
    print("Rational scale intervals",count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test_rails()
    test_shield()
    test_sums()
    test_scales()
