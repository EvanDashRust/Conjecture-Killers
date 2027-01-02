"""Exact checks of core pruning and support-wise detour inequalities."""
import itertools as it
from collections import Counter
from random import Random
import json
import networkx as nx
from check_separator import prices


def check(c, inc, x, y, counts):
    pairs = sorted(inc)
    allpaths = {}
    for i, j in it.permutations(pairs, 2):
        if (j,i) in allpaths:
            allpaths[i,j] = [p[::-1] for p in allpaths[j,i]]
        else:
            allpaths[i,j] = prices(c,inc,i,j)
    lo = {k: min(map(len, v))-1 for k,v in allpaths.items()}
    hi = {k: max(map(len, v))-1 for k,v in allpaths.items()}
    core = set(it.chain.from_iterable(p[1:-1] for p in allpaths[x,y]))
    assert nx.is_connected(c.subgraph(core))
    assert (inc[x] | inc[y]) <= core
    gates = {}
    for branch in nx.connected_components(c.subgraph(set(c)-core)):
        g = set(nx.node_boundary(c, branch))
        assert len(g) == 1
        u, = g
        gates.setdefault(u, set()).update(branch)
    counts["tests"] += 1
    counts["gates"] += len(gates)
    counts["coalesced"] += nx.number_connected_components(c.subgraph(set(c)-core))-len(gates)
    for u, group in gates.items():
        rep = next(p for p in allpaths[x,y] if u in p)
        prefix = rep[:rep.index(u)+1]
        assert not group.intersection(prefix)
        b = len(prefix)-1
        assert b <= hi[x,y]
        rooted = c.subgraph(group|{u})
        assert nx.is_connected(rooted)
        for j in pairs:
            if not group & inc[j]:
                continue
            assert j not in (x,y)
            arm = prices(c.subgraph(group), {u:set(c[u]) & group, j:inc[j] & group}, u,j) if nx.is_connected(c.subgraph(group)) else None
            # Use the gate itself as source, suppressing its possible direct
            # edge to j. All entries below must pass through the group.
            paths = [(*p,j) for v in group & inc[j]
                     for p in nx.all_simple_paths(rooted,u,v)]
            assert paths
            if arm is not None:
                assert sorted(paths) == sorted(arm)
            lifts = [prefix[:-1]+p for p in paths]
            assert all(p in allpaths[x,j] for p in lifts)
            counts["arm_paths"] += len(paths)
            r = min(map(len,paths))-1
            m = max(map(len,paths))-1
            assert r >= lo[x,j]-b
            assert b+m <= hi[x,j]
            assert (b+m)*lo[x,j] <= hi[x,j]*(b+r)
            counts["positive"] += r>0
            counts["farther_than_prefix"] += r>2*b
            for k in pairs:
                if k == j or not inc[k] & group:
                    continue
                tube = rooted.copy()
                tube.add_edges_from((j,v) for v in inc[j] & group)
                tube.add_edges_from((k,v) for v in inc[k] & group)
                for p in nx.all_simple_paths(tube,j,k):
                    assert tuple(p) in allpaths[j,k]
                    counts["hub_pair_lifts"] += 1
    for cut in range(1 << len(gates)):
        lost = {v for i,v in enumerate(gates) if cut >> i & 1}
        rem = set(c).difference(*(gates[v] for v in lost))
        assert nx.is_connected(c.subgraph(rem))
        harmed = {v for v in rem if set(c[v])-rem}
        assert harmed == lost
        assert all(set(p[1:-1]) <= rem for p in allpaths[x,y])
        counts["all_group_subsets"] += 1
    for h, j in it.permutations(set(inc)-{x},2):
        assert lo[h,j] >= lo[x,h]-hi[x,j]
        assert hi[h,j] <= hi[x,h]+hi[x,j]-2
        counts["metric_checks"] += 1


def main():
    c = Counter()
    rng = Random(11893)
    for g in nx.graph_atlas_g():
        if not 2 <= len(g) <= 6 or not nx.is_connected(g):
            continue
        for _ in range(4):
            inc = {i: set(rng.sample(list(g), rng.randrange(1, min(len(g),3)+1)))
                   for i in range(-4,0)}
            x = -1
            y = min((-4,-3,-2), key=lambda a:
                    min(len(p) for p in prices(g,inc,x,a)))
            check(g,inc,x,y,c)
    print("rooted atlas", json.dumps(c,sort_keys=True))
    # Many far labels at several gates. All max:min ratios at the root
    # are modest. A single gate can still supply many hub-to-hub paths.
    c=Counter()
    for b in range(2,8):
        g = nx.path_graph(b+1)
        inc = {-1:{0}, -2:{b}}
        n = b+1
        for gate in range(1,b):
            for j in range(2):
                chain = [gate,*range(n,n+3*b+j)]
                n += len(chain)-1
                nx.add_path(g,chain)
                inc.setdefault(-3,set()).add(chain[-1])
                inc.setdefault(-4,set()).add(chain[-2])
        check(g,inc,-1,-2,c)
    assert c["coalesced"] and c["hub_pair_lifts"] and c["farther_than_prefix"]
    print("shared attachment", json.dumps(c,sort_keys=True))


if __name__ == "__main__":
    main()
