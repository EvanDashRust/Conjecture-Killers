"""Real-contact controls of the marked layer proof."""
from itertools import combinations, product

import networkx as nx


def steps(path):
    return {frozenset(e) for e in zip(path,path[1:])}


def terminal_access(g):
    roles = marks = 0
    for m in range(1, len(g)-2):
        for raw in combinations(g, m):
            u = set(raw)
            labels = set().union(*(set(g[a]) for a in u)) - u
            if len(labels) != 3 or not nx.is_connected(g.subgraph(u)):
                continue
            for x in labels:
                others = labels-{x}
                if any(len(set(g[a]) & u) != 1 for a in others):
                    continue
                roles += 1
                desired = set(map(frozenset, g.subgraph(u | {x}).edges()))
                for y in others:
                    actual = set()
                    for p in nx.all_simple_paths(g.subgraph(u | {x,y}), x, y):
                        if len(p) > 2:
                            actual.update(steps(p))
                    assert desired <= actual
                marks += len(desired)
    return roles, marks


def paid(g):
    tests = surviving = 0
    cycles = [p for p in nx.simple_cycles(g) if len(p) >= 3]
    data = [(p, steps(p+p[:1])) for p in sorted(cycles,key=len)]
    for e in map(frozenset, g.edges()):
        for u in g:
            cyc = next(p for p,mask in data if u in p and e in mask)
            tests += 1
            j = cyc.index(u)
            route = cyc[j:]+cyc[:j]
            for i in range(1,len(route)):
                forward = route[:i+1]
                backward = [u]+route[i:][::-1]
                assert (e in steps(forward)) != (e in steps(backward))
            rest = g.subgraph(set(g)-set(cyc))
            for component in nx.connected_components(rest):
                hits = set(cyc) & set().union(*(set(g[v]) for v in component))
                assert len(hits)>=2 and hits-{u}
                surviving += 1
    return tests,surviving

def four():
    total = 0
    for order in range(4, 11):
        core = list(range(order))
        g = nx.cycle_graph(order)
        for x in core:
            for j in range(2):
                contact = ("a", x, j)
                g.add_edge(x,contact)
                for label in ("y","z"):
                    nx.add_path(g, [contact, (label, x, j), label])
        for a,b,c,d in combinations(core,4):
            for choices in product(range(2),repeat=4):
                result = ["y"]
                for (s,t,le,ri),(i,j) in [
                    ((a,b,"y","z"),choices[:2]),
                    ((c,d,"z","y"),choices[2:])]:
                    result.extend([(le,s,i),("a",s,i)])
                    result.extend(range(s,t+1))
                    result.extend([("a",t,j),(ri,t,j),ri])
                assert result[0] == result[-1]
                assert len(set(result)) == len(result)-1
                assert all(g.has_edge(x,y) for x,y in zip(result,result[1:]))
                total += 1
    return total


if __name__ == "__main__":
    roles = marks = tests = surviving = 0
    for graph in nx.graph_atlas_g():
        if len(graph) <= 3 or not nx.is_biconnected(graph):
            continue
        t,c = paid(graph)
        tests += t
        surviving += c
        if nx.node_connectivity(graph) >= 3:
            a,b = terminal_access(graph)
            roles += a
            marks += b
    assert marks and surviving
    print("light side roles and marked links to both labels", roles, marks)
    print("entry/cycle placements and surviving components", tests,surviving)
    print("four genuine choices with two different labels", four())
