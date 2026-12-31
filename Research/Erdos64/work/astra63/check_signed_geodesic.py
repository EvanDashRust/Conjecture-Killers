"""Controls for signed_geodesic_expansion.md and signed_escape_without_width.md.
Python 3 and networkx.  The small hosts only test the route geometry.
They need not be dyadic-free or satisfy the margin hypotheses.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
import networkx as nx

rnd=Random(543907)
counts=Counter()

def edge(x,y):
    return (min(x,y),max(x,y))

def edges(P):
    return tuple(edge(i,j) for i,j in zip(P,P[1:]))

def cost(P,weights):
    return sum(weights[e] for e in edges(P))

def minimum_hit(paths):
    if not paths:return set()
    pool=set().union(*paths)
    for k in range(1,len(pool)+1):
        for s in combinations(sorted(pool),k):
            if all(p.intersection(s) for p in paths):
                return set(s)
    raise AssertionError

def test_tiles(H, G, pair, weights):
    s,t=pair
    paths=list(nx.all_simple_paths(G,s,t))
    P=min(paths,key=lambda path:cost(path,weights))
    Pset=set(P)
    full={tuple(q) for q in paths}
    m=len(P)-1
    orig={v for v in G if len(G[v])<len(H[v])}
    pos={v:i for i,v in enumerate(P)}
    ear_graph=G.copy()
    ear_graph.remove_edges_from(edges(P))
    ears=[p for a,b in combinations(P,2) for p in nx.all_simple_paths(ear_graph,a,b)
          if not Pset.intersection(p[1:-1])]
    for ear in ears:
        i,j=pos[ear[0]],pos[ear[-1]]
        assert cost(ear,weights)>=cost(P[i:j+1],weights)>=j-i
    counts['proper returns']+=len(ears)
    for r,D in [(1,2),(1,3),(2,4)]:
        Z=set()
        for a,b in combinations(range(1+m//r),2):
            if b==a+1:continue
            ps=[set(p) for p in ears if pos[p[0]]//r==a and pos[p[-1]]//r==b]
            Z.update(minimum_hit(ps))
        touched=Z|{j for z in Z for j in H[z]}
        T=[nx.Graph() for _ in range(m//D+1)]
        for x in P:T[pos[x]//D].add_node(x)
        connectors=set()
        for x,y in zip(P,P[1:]):
            a=pos[x]//D
            if pos[y]//D!=a:
                connectors.add(edge(x,y))
            else:T[a].add_edge(x,y)
        for x,y in ear_graph.edges():
            if x in Pset-Z and y in Pset-Z and pos[x]//D==pos[y]//D:
                T[pos[x]//D].add_edge(x,y)
        off=G.subgraph(set(G)-Pset-Z)
        for comp in nx.connected_components(off):
            contacts={v for u in comp for v in G[u] if v in Pset-Z}
            if not contacts:continue
            bins={pos[v]//r for v in contacts}
            assert max(bins)-min(bins)<=1
            ids={pos[v]//D for v in contacts}
            if len(ids)==1:
                T[next(iter(ids))].add_edges_from(G.subgraph(contacts|comp).edges())
        options=[]
        for i,tile in enumerate(T):
            assert nx.is_connected(tile)
            sub=P[i*D:i*D+D]
            a,b=sub[0],sub[-1]
            for v in tile:
                if len(tile[v])==len(H[v]) or v in touched|orig: continue
                assert v in Pset and min(pos[v]-pos[a],pos[b]-pos[v])<=2*r+2
            if a==b:options.append([[a]])
            else:options.append(list(nx.all_simple_paths(tile,a,b)))
        for alt in product(*options):
            new=tuple(v for local in alt for v in local)
            assert new in full
            assert cost(new,weights)==sum(cost(p,weights) for p in alt)+sum(weights[z] for z in connectors)
            counts['tile paths']+=1
        counts['partitions']+=1
        counts['nonempty Z']+=bool(Z)

def atlas():
    for H in nx.graph_atlas_g():
        if not 4<=len(H)<=6 or min(dict(H.degree).values())<3:continue
        if nx.node_connectivity(H)<3:continue
        labels=sorted(H.edges())
        weights={edge(x,y):rnd.randint(1,14) for x,y in labels}
        for s,t in labels:
            if H.degree(s)!=3 or H.degree(t)!=3:continue
            G=H.copy()
            G.remove_edge(s,t)
            routes=[set(edges(p)) for p in nx.all_simple_paths(G,s,t)]
            slots=sorted(edge(x,y) for x,y in G.edges())
            bad={x:set() for x in slots}
            for g,w in combinations(slots,2):
                if not any({g,w}<=path for path in routes):
                    assert all(len(path.intersection({g,w}))==1 for path in routes)
                    bad[g].add(w)
                    bad[w].add(g)
                    F=G.copy()
                    F.remove_edges_from([g,w])
                    assert nx.number_connected_components(F)==2
                    for comp in nx.connected_components(F):
                        if len(comp)>1:
                            a,=comp.intersection({s,t})
                            b,=comp.intersection(g)
                            assert a!=b
                            test_tiles(H,F.subgraph(comp).copy(),(a,b),weights)
                    counts['three-edge pairs']+=1
            assert all(len(z)<=1 for z in bad.values())
            for _ in range(24):
                mult={x:rnd.choice((0,0,1,2,3)) for x in slots}
                places=[x for x in slots if mult[x]]
                heavy=sum(mult.values())
                deleted=None
                if heavy==1:deleted=places[0]
                if len(places)==2 and places[1] in bad[places[0]]:
                    if heavy==2:continue
                    if min(mult[x] for x in places)==1:
                        deleted=min(places,key=mult.get)
                surviving=[q for q in routes if deleted not in q]
                assert surviving
                q=min(surviving,key=lambda st:sum(weights[x] for x in st))
                if sum(mult[x] for x in q)==1:
                    assert any(sum(mult[x] for x in t)>=2 and q.intersection(t).intersection(places)
                               for t in routes)
                    counts['unary companion routes']+=1
                counts['heavy lists']+=1
            for g in [None]+slots:
                F=G.copy()
                if g is not None:F.remove_edge(*g)
                test_tiles(H,F,(s,t),weights)

def fractional():
    for trial in range(300):
        x=rnd.randint(1,4)
        l=rnd.randint(3,6)
        G=nx.complete_graph(x)
        cells={}
        for i in range(l):
            for _ in range(rnd.randint(1,2)):
                v=len(G)
                cells[v]=i
                G.add_edge(v,rnd.randrange(x))
        length={edge(a,b):rnd.randint(0,50) for a,b in G.edges()}
        nx.set_edge_attributes(G,length,'w')
        dist=dict(nx.all_pairs_dijkstra_path_length(G,weight='w'))
        eligible=[(v,w) for v,w in combinations(cells,2) if abs(cells[v]-cells[w])>=2]
        scale=min(dist[v][w] for v,w in eligible)
        if not scale:continue
        # Exact integral over the continuum of cut radii.
        d=[{v:min(F(dist[v][x],scale) for x in cells if cells[x]==i)
            for v in G} for i in range(l)]
        a,b=F(1,8),F(1,4)
        sweep=sorted({a,b}|{r for row in d for r in row.values() if a<r<b})
        avg=0
        for lower,upper in zip(sweep,sweep[1:]):
            t=(lower+upper)/2
            cut=[(u,v) for u,v in G.edges() if any((row[u]<=t)!=(row[v]<=t) for row in d)]
            Q=G.copy()
            Q.remove_edges_from(cut)
            assert all(not nx.has_path(Q,v,w) for v,w in eligible)
            avg+=len(cut)*(upper-lower)/(b-a)
            counts['distance cut ranges']+=1
        assert avg<=F(32*sum(length.values()),scale)
        awards=Counter()
        for bits in product([0,1],repeat=l):
            red={i for i in range(l) if bits[i]}
            blue={i for i in range(l) if all(abs(i-j)>=2 for j in red)}
            for v,w in eligible:
                if cells[v] in red and cells[w] in blue:awards[v,w]+=1
            counts['red blue partitions']+=1
        assert all(awards[e]*16>=2**l for e in eligible)
        counts['label metrics']+=1

if __name__=='__main__':
    atlas()
    fractional()
    for label,n in sorted(counts.items()):
        print(f'{label} = {n}')
    print('All finite geometry, compatibility and cut tests passed.')
