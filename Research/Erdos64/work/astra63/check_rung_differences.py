"""Finite controls for rung_budget.md and rung_differences.md. Python 3.10+.

All permutations through seven rungs, three deterministic edge-price schemes.
One longer control tests actual simultaneous routes through four rectangles.
No random inputs. Use assertions.
"""
from itertools import permutations, product

def rectangles(order):
    if not order:
        return [], []
    p = sorted(order)
    qidx = {i: r for r, i in enumerate(order)}
    disp = [qidx[i]-a for a, i in enumerate(p)]
    anchor = max(range(len(p)), key=lambda a: abs(disp[a]))
    h = abs(disp[anchor])
    if h <= 1:
        assert all(qidx[i] < qidx[j] for i, j in zip(p[::2], p[2::2]))
        return [], [p]
    i = p[anchor]
    js = [j for j in p if (j-i)*disp[anchor] > 0
          and (qidx[j]-qidx[i])*disp[anchor] < 0][:h]
    assert len(js) == h
    a = max(0, anchor-2*h)
    b = min(len(p), anchor+2*h+1)
    assert set([i, *js]) <= set(p[a:b]) & set(order[a:b])
    left = [j for j in order[:a] if j in p[:a]]
    right = [j for j in order[b:] if j in p[b:]]
    assert not (set(order[:a]) & set(p[b:]) or set(order[b:]) & set(p[:a]))
    assert len(p)-len(left)-len(right) <= 8*h+2 <= 18*(h-1)
    l, lr = rectangles(left)
    r, rr = rectangles(right)
    return l+[(i, js)]+r, lr+rr

def prices(m, scheme):
    if scheme == 0:
        return [1]*(m+1), [1]*(m+1), [1]*m
    if scheme == 1:
        return ([1+(i*7+2)%5 for i in range(m+1)],
                [1+(i*i+1)%7 for i in range(m+1)],
                [1+(i*17)%11 for i in range(m)])
    return ([2+(i%2) for i in range(m+1)],
            [1+2*((i+1)%2) for i in range(m+1)],
            [9 if i%3 == 0 else 1 for i in range(m)])

def check(order, scheme, exhaustive=True):
    m = len(order)
    boxes, rest = rectangles(list(order))
    unused = [j for leaf in rest for j in leaf[::2]]
    assert unused == sorted(unused)
    assert unused == [j for j in order if j in set(unused)]
    xp, yp, rp = prices(m, scheme)
    terminal = 2*m+1
    P = [0, *range(1, m+1), terminal]
    Q = [0, *(m+1+i for i in order), terminal]
    graph = [{} for _ in range(terminal+1)]
    def edge(i, j, p):
        assert i != j and j not in graph[i] and p >= 1
        graph[i][j] = graph[j][i] = p
    for rail, p in ((P, xp), (Q, yp)):
        for a, b, w in zip(rail, rail[1:], p):
            edge(a, b, w)
    for i in range(m):
        edge(1+i, m+1+i, rp[i])
    x = [sum(xp[:i+1]) for i in range(m)]
    y = [sum(yp[:order.index(i)+1]) for i in range(m)]
    # Each weight denotes a private chain of unit edges. Its internal
    # vertices have degree two, so contractions preserve all terminal paths.
    K = set()
    def dfs(v, seen, d):
        if v == terminal:
            K.add(d)
            return
        for u, w in graph[v].items():
            bit = 1 << u
            if not seen & bit:
                dfs(u, seen | bit, d+w)
    if exhaustive:
        dfs(0, 1, 0)
        assert m <= 3*(2*max(K)-sum(xp)-sum(yp))
        assert m <= 23*(len({a-b for a in K for b in K})-1)
    # Actual ordered vertex sequences. Each must be simple independently.
    def cost(path):
        assert path[0] == 0 and path[-1] == terminal
        assert len(path) == len(set(path))
        w = sum(graph[i][j] for i, j in zip(path, path[1:]))
        if exhaustive:
            assert w in K
        return w
    def follow(path, rail, target):
        a, b = rail.index(path[-1]), rail.index(target)
        step = 1 if b >= a else -1
        path.extend(rail[i] for i in range(a+step, b+step, step))
    found = set()
    for partners in product(*(js for _, js in boxes)):
        A, B, side = [0], [0], 0
        predicted = sum(xp)
        for (i, _), j in zip(boxes, partners):
            a, b = sorted((i, j))
            follow(A, P, a+1)
            A.append(a+m+1)
            follow(A, Q, b+m+1)
            A.append(b+1)
            H = rp[i]+rp[j]+abs(y[i]-y[j])-abs(x[i]-x[j])
            U, V = x[j]-y[j]+rp[j], y[j]-x[j]+rp[j]
            if i < j:
                assert (H-U, H-V) == (rp[i]+x[i]+y[i]-2*x[j],
                                      rp[i]+x[i]+y[i]-2*y[j])
            else:
                assert (H-U, H-V) == (rp[i]-x[i]-y[i]+2*y[j],
                                      rp[i]-x[i]-y[i]+2*x[j])
            follow(B, (P, Q)[side], 1+j+side*m)
            B.append(1+j+(1-side)*m)
            predicted += H-(U, V)[side]
            side = 1-side
        follow(A, P, terminal)
        follow(B, (P, Q)[side], terminal)
        actual = cost(A)-cost(B)
        assert actual == predicted-sum((xp, yp)[side])
        found.add(actual)
    assert len(found) >= 1+sum(len(js)-1 for _, js in boxes)
    return len(boxes), len(found)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    total = 0
    for m in range(1, 8):
        cases = 0
        for order in permutations(range(m)):
            for scheme in range(3):
                check(order, scheme)
                cases += 1
        print(f"rungs={m} exhaustive terminal spectra={cases}")
        total += cases
    print(f"total exhaustive hosts={total}")
    order = list(range(48))
    for start in (3, 14, 25, 36):
        order[start:start+3] = reversed(order[start:start+3])
    for scheme in range(3):
        n, count = check(order, scheme, exhaustive=False)
        assert n == 4
        print(f"48 rungs scheme={scheme} rectangles={n} different witnessed differences={count}")
    print("PASS. Longer control checks selected physical paths only.")
