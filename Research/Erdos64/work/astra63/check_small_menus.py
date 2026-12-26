"""Small-piece and accounting controls for small_price_menus.md.

The test graphs are not required to be dyadic-free. Python standard library.
"""
from itertools import combinations, product
from random import Random
from sys import version_info


def edge(x, y):
    return min(x, y), max(x, y)


def blocks(g, sites):
    tin, low = {}, {}
    stack = []
    out = []

    def dfs(x, par):
        tin[x] = low[x] = len(tin)
        for y in sorted(g[x] & sites):
            if y == par:
                continue
            if y in tin:
                low[x] = min(low[x], tin[y])
                if tin[y] < tin[x]:
                    stack.append(edge(x, y))
                continue
            stack.append(edge(x, y))
            dfs(y,x)
            low[x] = min(low[x], low[y])
            if low[y] >= tin[x]:
                verts = set()
                while True:
                    e = stack.pop()
                    verts.update(e)
                    if e == edge(x,y):
                        break
                out.append(verts)

    for x in sorted(sites):
        if x not in tin:
            dfs(x, -1)
            assert not stack
    return out


def paths(g, s, t, sites):
    def extend(p):
        if p[-1] == t:
            yield tuple(p)
        else:
            for y in g[p[-1]] & sites - set(p):
                yield from extend(p+[y])
    yield from extend([s])


def check_piece(g, s, t, sites, originals):
    pieces = blocks(g, sites)
    marks = {v for v in sites if g[v] - sites or v in (s, t)}
    multiplicity = {v:sum(v in p for p in pieces) for v in sites}
    joints = {v for v in sites if multiplicity[v] > 1}
    strings = set()
    payments = 0
    count = chain_count = 0
    for i,p in enumerate(pieces):
        j = p & joints
        if len(j) <= 1:
            assert (p - j) & marks
        if len(j) == 2 and not ((p-j) & marks):
            strings.add(i)
            continue
        payments += len(j | (p & marks))+2
        if len(p) < 3:
            continue
        # End-to-end test of the first-hit link argument. A path holds
        # its prefix and suffix fixed and takes a full passage in p.
        viable = False
        for x,y in combinations(p, 2):
            for a,b in ((x,y),(y,x)):
                if any(z in p and z in (s,t) and z not in (x,y) for z in p):
                    continue
                if s in p and s != a or t in p and t != b:
                    continue
                for pre in paths(g,s,a,set(g)-p | {a}):
                    for post in paths(g,b,t,set(g)-p | {b}):
                        if set(pre) & set(post):
                            continue
                        viable = True
                        assert all(pre[:-1]+m+post[1:] in originals
                                   for m in paths(g,a,b,p))
                        break
                    if viable:
                        break
                if viable:
                    break
            if viable:
                break
        assert viable
        count += 1

    while strings:
        i = strings.pop()
        chain = pieces[i].copy()
        occ = {v:1 for v in chain}
        while True:
            j = next((j for j in strings if (pieces[j] & chain) - marks
                      and any(multiplicity[v]==2 for v in (pieces[j]&chain)-marks)), None)
            if j is None:
                break
            strings.remove(j)
            for v in pieces[j]:
                occ[v] = occ.get(v,0)+1
            chain.update(pieces[j])
        ends = {v for v in chain & joints if occ[v] == 1}
        assert len(ends) == 2 and not (chain - ends) & marks
        payments += 2
        for v in chain-ends:
            assert g[v] <= chain
        if len(chain)>2:
            original = next(p for p in originals if set(p) & (chain-ends))
            i,j = sorted(original.index(v) for v in ends)
            assert set(original[i:j+1]) <= chain
            for q in paths(g,original[i],original[j],chain):
                assert original[:i]+q+original[j+1:] in originals
            chain_count += 1
    assert payments <= 24*len(marks)
    return count, chain_count


def graph_controls():
    n = 6
    backbone = {edge(i,i+1) for i in range(n-1)}
    extra = sorted(set(combinations(range(n),2)) - backbone)
    checks = chunks = series = 0
    for mask in range(1 << len(extra)):
        g = {i:set() for i in range(n)}
        for x,y in backbone | {e for j,e in enumerate(extra) if mask >> j & 1}:
            g[x].add(y)
            g[y].add(x)
        originals = set(paths(g,0,n-1,set(g)))
        for group in range(1, 1 << n):
            vs = {i for i in g if group >> i & 1}
            a,b = check_piece(g,0,n-1,vs,originals)
            chunks += a
            series += b
            checks += 1
    print('spanning-path hosts', 1 << len(extra), 'induced pieces', checks,
          'block extensions', chunks, 'nontrivial chains', series)


def batch_controls():
    rng = Random(6410)
    copied = runs = 0
    for _ in range(1200):
        g = {0:set()}
        parent = [-1]
        for x in range(1,rng.randint(6, 144)):
            u = rng.randrange(x)
            parent.append(u)
            g[x] = {u}
            g[u].add(x)
            while u:
                u = parent[u]
                if rng.random() < 0.4:
                    g[x].add(u)
                    g[u].add(x)
        order = []

        def visit(x):
            order.append(x)
            for y in sorted(g[x]):
                if parent[y] == x:
                    visit(y)
        visit(0)
        start = 0
        pieces = []
        while start < len(order):
            stop = start+rng.randint(2,20)
            vs = set(order[start:stop])
            start = stop
            def ancestors(q):
                out = set()
                while q:
                    q = parent[q]
                    out.add(q)
                return out
            front = ancestors(min(vs, key=order.index))
            last = max(vs, key=order.index)
            back = ancestors(last) | {last}
            pieces.append((front | vs, front | (back & vs)))
            copied += len(front)
            for v in vs - front - back:
                assert g[v] <= vs | front
        all_marks = set().union(*(m for _, m in pieces))
        for v in g:
            if sum(v in x for x,_ in pieces) > 1:
                assert v in all_marks
        runs += 1
    print('DFS controls, seed 6410', runs, 'extra ancestors', copied)


def powers():
    assert 20*2000 < 50000 and 11+500*20 < 50000 and 12 < 2*20
    assert 100+13 < 130 and 100-7*9 > 30
    assert 6 > 2*2 and 6+13 < 22 and 22+19 < 22*3
    assert 22*3 < 110 and 22*3+3 < 130
    print('scale and packet inequalities checked')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    graph_controls()
    batch_controls()
    powers()
    print('PASS. Small local controls only.')
