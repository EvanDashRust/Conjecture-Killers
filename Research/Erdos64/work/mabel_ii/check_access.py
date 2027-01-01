"""Exact checks of vertex prices, network integrality and the second pass.
Runs with Python 3.12, networkx. All graph costs are integers.
"""
from itertools import product
from random import Random
from fractions import Fraction

import networkx as nx


def stems(g, a, t):
    # All simple paths after trimming excess A or T visits.
    def extend(p):
        if p[-1] in t:
            yield p
            return
        for v in g[p[-1]]:
            if v not in p and v not in a-t:
                yield from extend(p+(v,))
    for v in a:
        yield from extend((v,))


def exact_opt(g, a, t, length):
    mask_cost = {0: 0}
    for p in stems(g, a, t):
        mask = sum(1 << i for i in p)
        val = length-len(p)
        if val<=0:
            continue
        for u,f in list(mask_cost.items()):
            if u & mask == 0:
                mask_cost[u|mask] = max(mask_cost.get(u|mask,0), f+val)
    return max(mask_cost.values())


def circulation(g, a, t, length):
    net = nx.DiGraph()
    n = len(g)
    for x in g:
        net.add_edge(x,~x,capacity=1,weight=1)
        for y in g[x]:
            net.add_edge(~x,y,capacity=n,weight=0)
    for x in a:
        net.add_edge("s",x,capacity=n,weight=0)
    for y in t:
        net.add_edge(~y,"t",capacity=n,weight=0)
    net.add_edge("t","s",capacity=n,weight=-length)
    cost, flow = nx.network_simplex(net)
    # A feasible integer dual from residual distances.
    arcs = []
    for x,y in net.edges():
        edge = net.edges[x,y]
        c, w = edge['capacity'], edge['weight']
        assert flow[x][y] in range(c+1)
        if flow[x][y]<c:
            arcs.append((x,y,w))
        if flow[x][y]>0:
            arcs.append((y,x,-w))
    d = {x:0 for x in net}
    for _ in range(len(net)):
        changed = False
        for x,y,w in arcs:
            if d[x]+w<d[y]:
                d[y] = d[x]+w
                changed = True
        if not changed:
            break
    assert not changed
    z = {v:max(0,d[~v]-d[v]-1) for v in g}
    # The artificial return can be binding when all vertices are in both sets.
    if a==t==set(g):
        z = {v:length-1 for v in g}
    for path in stems(g, a, t):
        assert sum(z[x]+1 for x in path)>=length
    assert sum(z.values())==-cost
    return -cost,z


def ball_check(g,a,z):
    # Discrete test of the integral bound on missed boundary sites. All
    # distances here are in 1/L units so it suffices to test integer times.
    d = {v:0 if v in a else 10**6 for v in g}
    for _ in g:
        for u in g:
            for v in g[u]:
                d[v] = min(d[v],d[u]+1+z[u])
    d = {v:c+1+z[v] for v,c in d.items()}
    paid = {v:0 for v in g}
    for t in range(max(c for c in d.values() if c < 10**6)+1):
        reached = {v for v in g if d[v]<=t}
        boundary = {v for u in reached for v in g[u] if d[v]>t}
        for v in boundary:
            if d[v]>t+1:
                assert d[v]-z[v]-1<=t<d[v]-1
                paid[v]+=1
    assert all(paid[v]<=z[v] for v in g)
    return sum(paid.values())


def flow_test():
    rng = Random(4582301)
    checked = wasted = mixed = 0
    for g in nx.graph_atlas_g():
        if len(g)<2:
            continue
        for j in range(6 if len(g)<6 else 3):
            a = set(rng.sample(list(g),rng.randint(1,len(g))))
            t = set(rng.sample(list(g),rng.randint(1,len(g))))
            length = rng.randint(2,12)
            val,z = circulation(g,a,t,length)
            assert exact_opt(g,a,t,length)==val
            wasted += ball_check(g,a,z)
            mixed += bool(a&t)
            checked += 1
    print("All path-pack optima = exact circulation = integral vertex dual",
          checked, "including overlapping terminal sets", mixed)
    print("Boundary losses charged to dual units", wasted)


def nonrepetition():
    # Construct routes through distinct selected labels on different base
    # paths. Repeated starts as final contacts are allowed before thinning.
    rng = Random(102493)
    trials = routes = detours = 0
    for _ in range(3000):
        r = rng.randint(2,9)
        ypool = [("external", j) for j in range(2*r)]
        paths = []
        seen = set()
        for i in range(r):
            n = rng.randint(3,11)
            route = [('root',i)]
            pos = 0
            while pos<n:
                if pos+1<n and ypool and rng.random()<.4:
                    j = rng.randrange(pos+1,n)
                    label = ypool.pop(rng.randrange(len(ypool)))
                    route += [(i,pos),('in',i,pos),label,('out',i,j),(i,j)]
                    pos = j+1
                    detours += 1
                else:
                    route.append((i,pos))
                    pos += 1
            route.append(('end',rng.randrange(2)))
            assert len(route)==len(set(route)) and not seen.intersection(route[:-1])
            seen.update(route[:-1])
            paths.append(route)
            routes += 1
        # Cyclic consecutive contacts. Every pair at a shared label, and
        # every pair at different labels after a second turn, is one cycle.
        ordered = [('root',i) for i in range(r)] + [('end',0),('end',1)]
        for i in range(r-1):
            j = i+1
            a,b = paths[i],paths[j]
            x,y = sorted([ordered.index(p[-1]) for p in (a,b)])
            # From i take its own path, turn at the end labels and descend j.
            turn = ordered[x:y+1]
            if turn[0]!=a[-1]:
                turn.reverse()
            cycle = a+turn[1:]+b[::-1][1:]
            assert len(set(cycle))==len(cycle)
            assert cycle[0]==('root',i) and cycle[-1]==('root',j)
            trials += 1
    print("Second-pass rethreadings",routes,"detours",detours,"simple cyclic pairs",trials)


def donation():
    # Check the ceiling of the donor count and exact rational inequality
    # for the order and seam test, including a zero number of outside bodies.
    cases = 0
    for v,a in [(8,2),(18,5),(31,8),(59,9)]:
        r = Fraction(v,a+1)
        for u,k,d in product(range(15),range(15),range(1,100)):
            ell = min(u,k)
            w = u-ell
            h = max(3,(w+d+a)//(a+1))
            assert k+h>=3 and ell+h<=k+h and h*(a+1)>=w+d
            assert h*v <= r*(w+d)+3*v
            # Try the first putative integer counterexample.
            high = int(r*d+(r-1)*w+3*v)+1
            assert w+high>h*v
            assert ell+h*v < u+high
            assert h*(v-1)+ell+h == ell+h*v
            cases += 1
    print("Donor comparisons over exact rationals",cases)


if __name__=="__main__":
    assert __debug__
    flow_test()
    nonrepetition()
    donation()
