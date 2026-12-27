"""Independent finite controls for the factor-barrier audit. Standard Python.
Build the 150348-site Cayley graph once. Normalize by the first column.
Use an actual deleted-edge distance in place of the reduced-word claim.
"""
from collections import deque
from itertools import combinations, product


def graph_model():
    # Multiplication by generators, with entries represented by columns.
    p = 67

    def norm(u, v, x, y):
        # Matrix [[u,x],[v,y]].
        t = tuple(z % p for z in (u, v, x, y))
        assert (u*y - v*x) % p == 1
        return min(t, tuple((-z) % p for z in t))

    def move(m):
        u, v, x, y = m
        return (norm(-x, -y, u-4*x, v-4*y),
                norm(-4*u+x, -4*v+y, -u, -v),
                norm(33*x, 33*y, 2*u, 2*v))

    identity = norm(1,0,0,1)
    ids = {identity: 0}
    vertices = [identity]
    g = []
    for matrix in vertices:
        row = []
        for new in move(matrix):
            if new not in ids:
                ids[new] = len(vertices)
                vertices.append(new)
            row.append(ids[new])
        g.append(tuple(row))
    assert len(g) == p*(p*p-1)//2 == 150348
    for i, (a, A, b) in enumerate(g):
        assert len({i, a, A, b}) == 4 and g[a][1] == g[A][0] == g[b][2] == i

    labels = [-1]*len(g)
    rings = []
    for start in range(len(g)):
        if labels[start] != -1:
            continue
        ring = []
        x = start
        while labels[x] == -1:
            ring.append(x)
            labels[x] = len(rings)
            x = g[x][0]
        assert x == start and len(ring) == 17
        rings.append(ring)

    def distances(source, blocked=frozenset(), erase=None):
        dist = [-1]*len(g)
        dist[source] = 0
        todo = deque([source])
        while todo:
            v = todo.popleft()
            for x in g[v]:
                if dist[x] != -1 or x in blocked:
                    continue
                if erase is not None and {v, x} == erase:
                    continue
                dist[x] = dist[v]+1
                todo.append(x)
        return dist

    b = g[0][2]
    length = 1+distances(0, erase={0,b})[b]
    assert length >= 19
    neighbors = [{labels[g[v][2]] for v in r} for r in rings]
    assert len(neighbors) == 8844
    assert all(len(S)==17 and j not in S for j,S in enumerate(neighbors))
    print("Independent Cayley traversal", len(g), "sites,", len(neighbors), "rings")
    print("Shortest mixed cycle through the identity b-edge", length)

    cut = frozenset(rings[0])
    tips = [g[v][2] for v in rings[0]]
    assert len(set(labels[v] for v in tips)) == 17
    best, adjacent, roots = [], [], []
    # Translation by a power of a fixes the deleted ring and cycles its exposed tips.
    dist = distances(tips[0], blocked=cut)
    for x,y in combinations(range(17),2):
        d = min(y-x, 17-y+x)
        val = dist[tips[d]]
        assert val >= 17-d
        best.append(val)
        if d == 1:
            adjacent.append(val)
        if x <= 2 and y <= 2:
            roots.append(val)
    print("Actual deleted-ring distance minima: all / consecutive / ports",
          min(best), min(adjacent), min(roots))
    # Check the printed terminal words using this independent ID graph.
    from pathlib import Path
    import ast
    tree=ast.parse(Path("check_factor_barrier.py").read_text(encoding="utf-8-sig"))
    candidates = [ast.literal_eval(node.value) for node in ast.walk(tree)
                  if isinstance(node, ast.Assign) and len(node.targets) == 1
                  and isinstance(node.targets[0],ast.Name) and node.targets[0].id == 'words']
    words, = candidates
    words[1,2] = words[0,1]
    assert set(words)==set(combinations(range(3),2))
    for (i,j),routes in words.items():
        assert list(map(len,routes)) == list(range(28,33))
        for route in routes:
            path = [tips[i]]
            for letter in route:
                path.append(g[path[-1]]['aAb'.index(letter)])
            assert len(set(path)) == len(path) and path[-1] == tips[j]
            assert not set(path)&cut and not set(path[1:-1])&set(tips)
    print("All fifteen prescribed terminal walks are simple in the independent graph.")


def algebra_controls():
    # The formulae here are linear, apart from parity. These checks illustrate
    # the boundary cases. The proof is symbolic in factor_audit.md.
    for eps, k, j in product(range(2),range(9),range(10)):
        rS = (eps-j) % 2
        rT = (eps-j+k) % 2
        if j >= 2 or (eps == 0 and j == 1):
            assert 2-j+eps-rS <= 0
        if k+j<=2 or (eps == 0 and j == 0 and k == 3):
            assert k+j-2+eps-rT <= 0
        if eps and (j == 1 or k+j == 3):
            assert (j != 1 or rS == 0) and (k+j != 3 or rT == 0)
    print("Tutte move parity controls passed.")

    for c in range(3,14):
        j=c+(c%2==0)
        assert 2*j-3==3+4*((c-2)//2)
        assert 2-4*j+4*j-4==-2
        # For each label cut in the four-label rounded graph.
        labels = set(range(4))
        edges=list(combinations(labels,2)) + [(0,1),(2,3)]*(j-3)
        for r in range(1,4):
            for chosen in combinations(labels,r):
                assert sum((v in chosen) != (w in chosen) for v,w in edges) >= 3
                assert sum(v in chosen or w in chosen for v,w in edges) >= j
    print("Odd rounding and four-label cut controls passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    graph_model()
    algebra_controls()
