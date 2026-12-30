"""Check incidence tree bags on small physical fixtures. No power avoidance needed."""
from check_absolute_polynomial_band import endpoints, graph, make_case, blocks
from random import Random


def visit(g, v, path, bag, parent):
    bag[v] = path | {v}
    for w in sorted(g[v]):
        if w not in bag:
            parent[w] = v
            visit(g, w, bag[v], bag, parent)


def run(groups, cut):
    classes = []
    for g in groups:
        classes.extend(blocks([e for e in g if cut.isdisjoint(e)]))
    data = [endpoints(c) for c in classes]
    adj = graph(set().union(*classes))
    bag, parent = {}, {}
    for v in sorted(adj):
        if v not in bag:
            visit(adj, v, set(), bag, parent)
    for v in adj:
        assert all(v in bag[w] or w in bag[v] for w in adj[v])
    counts = {i: 0 for i in bag}
    for members in data:
        part = {i for i, b in bag.items() if len(members & b) >= 2}
        assert set().union(*(bag[i] for i in part)) >= members
        assert sum(parent.get(i) not in part for i in part) == 1
        for i in part:
            counts[i] += 1
    for i, c in counts.items():
        assert 2*c <= len(bag[i])*(len(bag[i])-1)
    return len(classes), sum(counts.values())


if __name__ == "__main__":
    r = Random(64519)
    n = count = load = 0
    for j in range(110):
        family = make_case(7, j%2)
        vertices = sorted(set().union(*(endpoints(g) for g in family)))
        for k in range(5):
            c, t = run(family, set(r.sample(vertices, k)))
            n += 1
            count += c
            load += t
    print("DFS fixtures, centers, extra entries", n, count, load)
    for k in (2, 3, 10, 100, 300):
        windmill = [{(0, 2*i+1), (0, 2*i+2), (2*i+1, 2*i+2)} for i in range(k)]
        assert run(windmill, set()) == (k, 2*k)
    print("windmills through 300 classes")
    for c in range(3, 10000):
        w = c*c+1
        assert (2*c)**12 > w+w*(w-1)//2
    print("minor contradiction through 9999")
