"""Simple-path and witness-order checks. Run python -B expander_ap_free_check.py."""
from itertools import combinations, permutations
from random import Random

import networkx as nx


def approach_pair(F, x, y, cycle):
    def choices(a):
        if a in cycle:
            return [[a]]
        return [p for b in cycle for p in nx.all_simple_paths(F, a, b)
                if set(p[:-1]).isdisjoint(cycle)]

    pairs = [(p, q) for p in choices(x) for q in choices(y)
             if set(p).isdisjoint(q)]
    return min(pairs, key=lambda pair: len(pair[0])+len(pair[1]))


def true_routes():
    tested = real = altered = 0
    for G in nx.graph_atlas_g():
        if len(G)<5 or len(G)>6 or nx.node_connectivity(G)<3:
            continue
        for x, y in list(G.edges())[:2]:
            F = G.copy()
            F.remove_edge(x, y)
            assert nx.is_biconnected(F)
            H = F.subgraph(set(F)-{x,y})
            for a, b in combinations(H,2):
                for p in nx.all_simple_paths(H,a,b):
                    tested += 1
                    j = nx.shortest_path(F,a,b)
                    hits = [i for i,v in enumerate(p) if v in j]
                    for left, right in zip(hits, hits[1:]):
                        if left+1>=right:
                            continue
                        lo, hi = sorted((j.index(p[left]),j.index(p[right])))
                        C = nx.path_graph(p[left:right+1])
                        nx.add_path(C,j[lo:hi+1])
                        assert all(C.degree(i)==2 for i in C)
                        r,s = approach_pair(F,x,y,C)
                        covered = set()
                        for arc in nx.all_simple_paths(C,r[-1],s[-1]):
                            route = r[:-1] + arc + s[-2::-1]
                            assert route[0] == x and route[-1] == y
                            assert nx.is_simple_path(F, route)
                            covered.update(frozenset(edge) for edge in
                                           zip(route,route[1:]))
                            real += 1
                            for l, u in combinations(range(1,len(route)-1),2):
                                inside = route[l:u+1]
                                if not set(inside)<=set(p[left+1:right]):
                                    continue
                                intervals = set(p[min(map(p.index,inside)):
                                                  max(map(p.index,inside))+1])
                                if set(inside)!=intervals:
                                    continue
                                Z = (set(r)|set(s)|set(j))-set(p)
                                W = F.subgraph(set(F)-Z-(set(p)-intervals))
                                for path in nx.all_simple_paths(W,inside[0],inside[-1]):
                                    R = route[:l]+path+route[u+1:]
                                    assert nx.is_simple_path(F,R)
                                    assert R[1]==route[1] and R[-2]==route[-2]
                                    altered += path!=inside
                        assert all(frozenset(edge) in covered for edge in
                                   zip(p[left:right],p[left+1:right+1]))
    F = nx.complete_graph(10)
    F.remove_edge(0,9)
    route = list(range(10))
    p = route[1:9]
    j = [1,8]
    for order in permutations(p[2:-2]):
        path = [p[1],*order,p[-2]]
        assert set(path).isdisjoint(j)
        R = route[:2]+path+route[-2:]
        assert nx.is_simple_path(F,R) and R[1]==1 and R[-2]==8
        altered += R!=route
    assert altered>0
    return tested, real, altered


def interval_cut():
    rng = Random(81812)
    trials = selected = 0
    for _ in range(500):
        intervals = [(i,j,{rng.randrange(100) for k in range(4)})
                     for i,j in combinations(range(36),2)
                     if rng.randrange(4) == 0]
        end = -1
        cut = set()
        used = set()
        while True:
            available = [(i,j,h) for i,j,h in intervals if
                         i>end and h.isdisjoint(used)]
            if not available:
                break
            a,end,add = min(available,key=lambda p:p[1])
            cut.add(end)
            used.update(add)
            selected += 1
        assert all(not used.isdisjoint(h) or
                   any(i<=z<=j for z in cut) for i,j,h in intervals)
        trials += 1
    return trials, selected


def even_switches():
    trials = tests = 0
    k = 4
    for order in permutations(range(6)):
        for idx in combinations(range(6), k):
            if [order[i] for i in idx] not in (
                    sorted(order[i] for i in idx),
                    sorted((order[i] for i in idx),reverse=True)):
                continue
            left = [2*i+1 for i in idx]
            right = [2*order[i]+21 for i in idx]
            for choice in range(1<<k):
                path = [0]
                for i in range(k):
                    a, b = left[i], right[i]
                    if i%2:
                        a,b = b,a
                    step = 1 if path[-1] < a else -1
                    path.extend(range(path[-1]+step,a+step,step))
                    path.extend([(i,(choice>>i)&1),b])
                path.extend(range(path[-1]+1,13))
                assert len(path)==len(set(path))
                assert path[0]==0 and path[-1]==12
                tests += 1
            trials += 1
    return trials, tests


def free_order():
    """An expired obstruction can meet a discarded middle, never a new window."""
    count = 0
    for k in range(1,6):
        P = list(range(4*k+1))
        blocked = set(range(2,4*k,4))
        extra = {50+i for i in range(4*k)}
        for perm in permutations(range(k)):
            for bits in range(1<<k):
                path = [P[0]]
                for i in range(k):
                    q = 50+4*perm[i]
                    alt = [q,q+1,q+2]
                    if bits & (1<<i):
                        alt = [q+2,q+3,q]
                    path += [4*i+1] + alt + [4*i+3,4*i+4]
                assert len(path) == len(set(path))
                assert set(path).isdisjoint(blocked)
                assert set(path)-extra == set(P)-blocked
                count += 1
    return count


if __name__ == '__main__':
    print('rails, covered terminal routes, changes', *true_routes())
    print('ordered scans, selected witnesses', *interval_cut())
    print('even switch systems, independent realizations', *even_switches())
    print('preselected protector trials', free_order())
