"""Run python -B shared_anchor_regions_check.py with NetworkX."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng = Random(16807)


def crossing(i, s, u, v, base, bits):
    # Each optional middle vertex extends one of two successive edges.
    path = [u] + [(i, s, t) for t in range(1, base)] + [v]
    for t in (1, 0):
        if bits[t]:
            path.insert(t+1, (i, s, t, "private"))
    return path


def joins(p, q):
    assert p[0] == q[0]
    sign = 1 if p[1] <= q[1] else -1
    return [(p[0], j) for j in range(p[1] + sign, q[1] + sign, sign)]


def paths():
    lifted = joins0 = fixtures = 0
    for q, cycle, _ in product((2,3,4), (False,True), range(4)):
        supports = []
        for i in range(q):
            t = rng.randrange(3,8)
            opts = []
            for s in range(2):
                u = (i,rng.randrange(3))
                v = ((i+1)%q if cycle else i+1, rng.randrange(3))
                p = t + s*rng.randint(1,2*q+1-4)
                opts.append((u,v,p))
            supports.append(opts)
        all_values = set()
        for choice in product(range(2),repeat=q):
            chosen = [supports[i][s] for i,s in enumerate(choice)]
            start = chosen[0][0] if cycle else (0,0)
            end = start if cycle else (q,2)
            values = set()
            for bits in product((0,1),repeat=2*q):
                route = [start]
                for i,(u,v,p) in enumerate(chosen):
                    extra = joins(route[-1],u)
                    joins0 += not extra
                    route += extra
                    section = crossing(i, choice[i], u,v,p,bits[2*i:2*i+2])
                    assert len(section)-1 == p+sum(bits[2*i:2*i+2])
                    route += section[1:]
                route += joins(route[-1],end)
                assert route[0] == start and route[-1] == end
                assert len(route) == len(set(route)) + int(cycle)
                values.add(len(route)-1)
                lifted += 1
            assert len(values) == 2*q+1 and max(values)-min(values)==2*q
            all_values |= values
        assert len(all_values)==max(all_values)-min(all_values)+1
        assert min(all_values) <= 2*(q + int(not cycle)) + sum(x[0][2] for x in supports)
        assert max(all_values) >= sum(x[1][2] for x in supports)+2*q
        fixtures += 1
    print("Chains and cycles",fixtures,"physical lifts",lifted,"coincident arrivals",joins0)


def width():
    checked = 0
    for q,k in product(range(2,20),range(1,13)):
        w = q*k
        for d in (w,w+1,w+2):
            # Only one component switches between two distinct bases.
            values = set(range(w+1)) | set(range(d,d+w+1))
            assert (len(values) == max(values)+1) == (d<=w+1)
            checked += 1
    print("Overlap and sharp failure tests",checked)


def projection():
    checked = 0
    for t,_ in product(range(2,9),range(200)):
        seen = Counter()
        for j in range(t*t//4+1):
            order = rng.sample(range(t),t)
            for i in range(1,t):
                pair = (order[rng.randrange(i)],order[i])
                seen[tuple(sorted(pair))] += 1
        H = nx.Graph()
        H.add_nodes_from(range(t))
        H.add_edges_from(e for e,c in seen.items() if c>=2)
        assert nx.is_connected(H)
        checked += 1
    for r in range(4,40):
        G = nx.Graph()
        incidence = nx.Graph()
        for i in range(r):
            G.add_edges_from([(-1,i),(-1,(i+1)%r)])
            incidence.add_edges_from([(r+i,j) for j in (-1,i,(i+1)%r)])
        assert nx.is_tree(G)
        assert nx.is_path(incidence,[v for i in range(r) for v in (i,r+i)]+[0])
    print("Tier selections",checked,"common-center examples",36)


if __name__ == "__main__":
    paths()
    width()
    projection()
