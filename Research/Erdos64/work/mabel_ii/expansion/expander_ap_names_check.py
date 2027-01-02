"""Finite checks for joint charging, first-hit approach changes and name tests."""
from itertools import combinations, product
from random import Random
import networkx as nx


def laminar_chains():
    """Random ordered forests, preserving every end while opening rungs."""
    rng = Random(712729)
    trials = total = 0
    for r in range(1,21):
        for _ in range(30):
            children = {v:[] for v in range(-1,r)}
            for v in range(r):
                children[rng.randrange(-1,v)].append(v)
            at = []
            spans = {}
            def visit(v):
                left = len(at)
                at.append(v)
                for c in children[v]:
                    visit(c)
                right = len(at)
                at.append(v)
                spans[v] = (left,right)
            for v in children[-1]:
                visit(v)
            chains = []
            for root in [-1]+[v for v in range(r) if len(children[v])>1]:
                for v in children[root]:
                    C = [v]
                    while len(children[C[-1]])==1:
                        C.append(children[C[-1]][0])
                    chains.append(C)
            leaves = sum(not children[v] for v in range(r))
            assert len(chains)<=2*leaves
            assert sorted(sum(chains,[])) == list(range(r))
            used = set()
            price = joins = 0
            for C in chains:
                p = []
                for step,v in enumerate(C):
                    a,b = spans[v]
                    if step%2:
                        a,b = b,a
                    if p:
                        sign = 1 if p[-1]<a else -1
                        joins += abs(a-p[-1])
                        p.extend(range(p[-1]+sign,a,sign))
                    w = rng.randint(2,15)
                    price += w
                    p.extend([a]+[(v,i) for i in range(1,w)]+[b])
                assert len(p)==len(set(p))
                assert used.isdisjoint(p)
                used.update(p)
            assert len(used) == price+joins+len(chains)
            assert joins <= 2*r-1
            total += r
            trials += 1
    return trials,total


def first_hits():
    rng = Random(2709)
    tests = moved = frozen = 0
    for _ in range(160):
        U = [[-10,-9,-8,-7,0],[-6,-5,-4,-3,3]]
        C = {0,1,2,3}
        auxiliary = nx.Graph()
        auxiliary.add_nodes_from(range(-10,6))
        owners = {v:{v} for v in auxiliary}
        # One long open arm counts once. It can be hit in its interior.
        owners[4] = owners[5] = {4,5}
        for a,b in combinations(range(-10,5),2):
            if rng.random()<0.1:
                auxiliary.add_edge(a,b)
        auxiliary.add_edges_from([(4,5),(5,1)])
        def count(path):
            return len({min(owners[v]) for v in path})
        def options(u):
            yield (len(u)-1, u, [u[-1]])
            for j,x in enumerate(u[:-1]):
                for y in C:
                    for q in nx.all_simple_paths(auxiliary,x,y,cutoff=4):
                        if set(q[1:]) & set(u[:j+1]) or count(q)>4:
                            continue
                        if C.isdisjoint(q[:-1]):
                            yield (j,u[:j]+q,q)
        p,q = min(((p,q) for p,q in product(*map(options,U))
                   if set(p[1]).isdisjoint(q[1])),key=lambda z:z[0][0]+z[1][0])
        lost = set().union(*(owners[v] for v in p[2]+q[2]))
        K = auxiliary.subgraph(set(auxiliary)-lost)
        for x in C-lost:
            for v in (set(p[1])|set(q[1]))-lost:
                for path in nx.all_simple_paths(K,x,v,cutoff=4):
                    assert count(path)>4
                frozen += 1
        moved += p[0]+q[0]<8
        tests += 1
    return tests,moved,frozen


def reroute():
    checked = changed = 0
    for H in nx.graph_atlas_g():
        if not 3<=len(H)<=6 or not nx.is_biconnected(H):
            continue
        for x, v in H.edges():
            F = H.copy()
            F.remove_edge(x,v)
            paths = list(nx.all_simple_paths(F,x,v))
            M = max(len(p)-1 for p in paths)
            for w in set(F)-{x,v}:
                previous = min(len(p)-1-p.index(w) for p in paths if w in p)
                new = min(p.index(w) for p in paths if w in p)
                assert new <= M
                assert any(p.index(w)==new and v not in p[:new+1]
                           for p in paths if w in p)
                checked += 1
                changed += previous!=new
    return checked,changed


if __name__ == '__main__':
    print('laminar chain systems, opened branches', *laminar_chains())
    print('two-approach systems, changes, residual pairs', *first_hits())
    print('reversed accesses, changed ordinary prices', *reroute())
