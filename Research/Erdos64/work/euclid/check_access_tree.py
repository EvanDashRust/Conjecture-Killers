"""Real two-tail costs, triangle identity at every site, and the arrows."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx

out = Counter()
rng = Random(649351)


def cost(g, p):
    return sum(g[x][y].get('weight', 1) for x, y in zip(p, p[1:]))


def up(a):
    return sum(max(0,j-i) for i,j in zip(a,a[1:]))


def pairs(g,s,t):
    paths = list(nx.all_simple_paths(g,s,t))
    if not paths:
        return None
    mu = {}
    w = {}
    for p in sorted(paths, key=lambda p:cost(g,p)):
        c = cost(g,p)
        for z in p:
            mu.setdefault(z,c)
        for i,j in zip(p,p[1:]):
            w.setdefault((i,j),c)
            w.setdefault((j,i),c)
    tau = {}
    def choices(i, j):
        return [[i]] if i==j else list(nx.all_simple_paths(g,i,j))
    left = {i:choices(i,s) for i in g}
    right = {i:choices(i,t) for i in g}
    def profile(p):
        arr = [mu[p[0]]]
        for x,y in zip(p,p[1:]):
            arr.extend([w[x,y],mu[y]])
        return arr
    for x,y in combinations(sorted(mu),2):
        tests = [(p,q,cost(g,p)+cost(g,q)) for i,j in ((x,y),(y,x))
                 for p in left[i] for q in right[j] if set(p).isdisjoint(q)]
        z = min(a[2] for a in tests)
        tau[x,y] = tau[y,x] = z
        for p,q,c in tests:
            penalty = up(profile(p))+up(profile(q))
            assert penalty <= c-z
            out["pairs_of_arms"] += 1
            out["outward_rise"] += penalty>0
            out["optimal"] += c==z
    for x,y,z,t0 in combinations(mu,4):
        a = [tau[x,y]+tau[z,t0],tau[x,z]+tau[y,t0],tau[x,t0]+tau[y,z]]
        assert a.count(min(a))>=2
        out["four_point"] += 1
    return paths, mu, w, tau


def verify(g,s,t,weighted=False):
    data = pairs(g,s,t)
    if not data:
        return
    paths,mu,w,tau = data
    out["tests"] += 1
    if weighted:
        return
    prev = None
    for m in sorted(set(mu.values())):
        old = {x for x in mu if mu[x]<m}
        new = {x for x in mu if mu[x]==m}
        f = old | new
        dist = lambda x,y: 0 if x==y else m-tau[x,y]
        for v in f:
            for u in set(g[v]) & f:
                assert w[v,u] == 1+tau[v,u]
                assert dist(v,u) in (0,1) or v in old and u in old
            if len(f)<3:
                continue
            lam = max(tau[x,v]+tau[v,y]-tau[x,y] for x,y in combinations(f-{v},2))
            mx = max(w[v,x] for x in set(g[v]) & f)
            assert lam == (mx-2 if v in (s,t) else max(mu[v],mx-2))
            assert lam <= m
            out["arm_identity"] += 1
        if not old:
            prev=m
            continue
        for p in paths:
            if len(p) != m+1 or not new.intersection(p):
                continue
            active = [i for i,x in enumerate(p) if x in new]
            first, last = min(active)-1,max(active)+1
            for i,j in combinations(range(first,last+1),2):
                assert dist(p[i],p[j])==j-i
                out['geodesic_pairs'] += 1
        if not any(m+1<=len(p)-1<=m+2 and set(p) & new for p in paths):
            layer(g,old,new,m,tau,dist,prev)
        prev=m


def layer(g,old,new,m,tau,dist,a):
    h = nx.Graph((u,v) for u,v in g.edges if {u,v}<=old|new and {u,v} & new)
    assert set(h)>=new
    x = set(h)-new
    b = {v for v in new if h.degree(v)==2}
    c = nx.number_connected_components(h)
    assert all(h.degree(v)>=2 for v in new)
    assert len(new)<= len(x)+5*len(b)-2*c
    R = nx.DiGraph()
    for u in h:
        for v,w in combinations(h[u],2):
            if dist(v,w)<2:
                assert dist(v,w)==0
                R.add_edges_from([(u,v),(u,w)])
    for u,v in R.edges:
        assert v in new and not R.has_edge(v,u)
        other = set(h[v])-{u}
        assert all(dist(i,j)==0 for i,j in combinations(other,2))
        out['arrows'] += 1
    assert nx.is_directed_acyclic_graph(R)
    assert R.size()<=4*len(b)
    if m-a>=3:
        assert len(b)>=2 and len(new)<=8*len(b)-2*c
        out["large_gap_layers"] += 1
    used = 0
    for u in x:
        if len(old)==2:
            twice=m
        else:
            twice=m-max(tau[u,w]+tau[v,u]-tau[v,w] for w,v in combinations(old-{u},2))
        used += max(0,(twice-1)//2)
    assert used<=3*len(b)
    out['layers'] += 1


for g in nx.graph_atlas_g():
    if 3<=len(g)<=7 and g.size() <=10 and nx.is_connected(g):
        s,t=rng.sample(sorted(g),2)
        verify(g,s,t)
        h=g.copy()
        for x,y in h.edges:
            h[x][y]['weight']=rng.choice([0,1,5,11,3,10**8])
        verify(h,s,t,True)

# Many paths on one level step. The extra direct terminal edge is the old layer.
for d in range(3,9):
    for r in (2,3,5):
        g = nx.Graph([(0,1)])
        for j in range(r):
            base=2+j*(d-1)
            nx.add_path(g,[0]+list(range(base,base+d-1))+[1])
        verify(g,0,1)
# An internal split with two successors, and two disjoint terminal rays to its left.
g=nx.Graph([(0,1),(0,2),(2,3),(2,4),(3,5),(4,6),(5,1),(6,1)])
verify(g,0,1)
print(dict(sorted(out.items())))
