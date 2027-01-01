"""Local certificate for radial_triangle.md and physical controls for both counts."""
from collections import defaultdict, Counter
from itertools import product, combinations
from random import Random


def vertex(G, a):
    G.setdefault(a, set())


def edge(G, a, b):
    assert a != b and b not in G.get(a, ())
    vertex(G, a)
    vertex(G, b)
    G[a].add(b)
    G[b].add(a)


def path(G, a, b, length):
    def visit(x, n, used):
        if n == 1:
            return b in G[x]
        return any(visit(y, n-1, used | {y}) for y in G[x] if y not in used)
    return visit(a, length, {a, b})


def forbidden(G):
    for a in G:
        for b in G[a]:
            if a < b and (path(G, a, b, 3) or path(G, a, b, 7)):
                return True
    return False


def score(q, b=False, flag=False):
    # Input list gives q of each U child.
    if not q:
        return -1
    if len(q) == 1:
        return [-2, 9, 10][min(q[0], 2)]
    if len(q) > 2 or max(q) + b > 2:
        return -3
    pair = tuple(sorted(q))
    if pair == (1, 1):
        return 11 if b else (15 if flag else 5)
    return {(0, 0): -3, (0, 1): 6, (0, 2): 3, (1, 2): 6, (2, 2): 11}[pair]


def local_table():
    values = defaultdict(list)
    tried = 0
    for b in [0, 1]:
        for i, j in product(range(3-b), repeat=2):
            A = list(range(3, 3+i))
            B = list(range(5, 5+j))
            crosses = list(product(A, B))
            siblings = list(combinations(A, 2)) + list(combinations(B, 2))
            for mask in range(1 << (len(siblings)+2*len(crosses))):
                tried += 1
                H = {}
                edge(H, 0, 1)
                edge(H, 0, 2)
                if b:
                    edge(H, 1, 2)
                for u in A:
                    edge(H, 1, u)
                for v in B:
                    edge(H, 2, v)
                k = 0
                for u, v in siblings:
                    if mask >> k & 1:
                        edge(H, u, v)
                    k += 1
                merged = 0
                for u, v in crosses:
                    if mask >> k & 1:
                        edge(H, u, v)
                    if mask >> (k+1) & 1:
                        edge(H, u, 7+merged)
                        edge(H, v, 7+merged)
                        merged += 1
                    k += 2
                if max(map(len, H.values())) > 3 or forbidden(H):
                    continue
                s = 10*merged
                for W, other in ((A, B), (B, A)):
                    f = len(W) == len(other) == 2 and any(
                        other[r] in H[W[0]] and other[1-r] in H[W[1]] for r in (0, 1))
                    h = len(W) == 2 and W[1] in H[W[0]]
                    s += score([3-len(H[v]) for v in W], h, f)
                for flag in [0, 1]:
                    if flag and (b or i != 1 or j != 1 or merged):
                        continue
                    a = score([i, j], bool(b), bool(flag))
                    assert s-a >= 1
                    values[b, min(i,j), max(i,j), flag, a].append(s)
    print("Local masks before filters", tried)
    print("b i j flag parent minimum count")
    for key, row in sorted(values.items()):
        print(*key, min(row), len(row))
    assert len(values) == 10 and sum(map(len, values.values())) == 132


def inspect(G, root, tally):
    n = len(G)
    tally["fixtures"] += 1
    tally["sites"] += n
    todo = [root]
    d = {root: 0}
    inc = {root: []}
    for x in todo:
        for y in G[x]:
            if y not in d:
                d[y] = d[x]+1
                inc[y] = []
                todo.append(y)
            if d[y] == d[x]+1:
                inc[y].append(x)
    assert len(d) == n
    dom = {root: {root}}
    par, jump = {}, {}
    for x in todo[1:]:
        s = set.intersection(*(dom[y] for y in inc[x]))
        par[x] = max(s, key=d.__getitem__)
        dom[x] = s | {x}
        jump[x] = d[x]-d[par[x]]
        assert (jump[x] == 1) == (len(inc[x]) == 1)
        assert jump[x] not in (2,4)
    U = {x for x in jump if jump[x] == 1}
    S = {x for x in jump if jump[x] == 3}
    X = {x for x in jump if jump[x] > 4}
    tally["short"] += len(S)
    tally["long"] += len(X)
    # All horizontal costs from actual dominators.
    h1, h2, deep, tr = [], [], [], []
    for x in G:
        for y in G[x]:
            if x >= y or d[x] != d[y]:
                continue
            h = d[x]-max(d[v] for v in dom[x] & dom[y])
            row = h1 if h == 1 else (h2 if h == 2 else deep)
            row.append((x,y))
            if h == 2 and any(set(inc.get(v, [])) == {x,y} for v in G[x] & G[y] & S):
                tr.append((x,y))
    tally["deep"] += len(deep)
    tally["height1"] += len(h1)
    tally["height2"] += len(h2)
    tally["otherTriangles"] += len(tr)
    z = sum(len(G[x]) < 3 for x in G)
    sig = sum(max(0, len(G[x])-3) for x in G)
    assert n <= 36+8*z+25*len(X)+16*len(deep)+16*len(h1)+7*len(tr)+52*sig
    assert n <= 54+22*z+106*sig+70*len(X)+44*len(deep)
    children = {v: [] for v in G}
    all_children = {v: [] for v in G}
    for v, u in par.items():
        all_children[u].append(v)
        if v in U:
            children[u].append(v)
    q = {v:len(row) for v,row in children.items()}
    phi = {v:10 if v in S else 0 for v in G}
    for v in U:
        cs = children[v]
        h = len(cs)==2 and cs[1] in G[cs[0]]
        flag = False
        if len(cs)==2 and not h and all(q[x]==1 for x in cs):
            v0,v1 = cs
            flag = any(u != t and d[u]==d[t]==d[v0] and par[u]==par[t]!=v
                       for u in G[v0] & U for t in G[v1] & U)
            if flag:
                tally["flags"] += 1
                assert not set(all_children[v]) & S
        phi[v] = score([q[x] for x in cs],h,flag)
    bad = {v for v in G if len(G[v]) != 3 or G[v]&X}
    bad.update(y for ends in deep for y in ends)
    costs = Counter()
    for a in G:
        bill = max(0, 1+phi[a]-sum(phi[v] for v in all_children[a]))
        if a == root:
            costs["root"] += bill
        elif a in X:
            costs["long"] += bill
        elif a in S and not q[a]:
            costs["short0"] += bill
            assert len(inc[a]) >= 3 or a in bad
        elif a in S and q[a] >= 2:
            costs["shortMany"] += bill
        elif q[a] >= 3:
            costs["high"] += bill
        else:
            if bill:
                assert (a in S and any(v in bad for v in children[a])
                        or any(len(G[v]) > 3 or any(w in bad for w in children[v])
                               for v in children[a]))
            costs["rest"] += bill
    assert sum(costs.values()) >= n
    sigma = lambda W: sum(max(0,len(G[v])-3) for v in W)
    assert costs["root"] <= 10+3*sigma({root})
    assert costs["long"] <= 4*len(X)+3*sigma(X)
    assert costs["short0"] <= 11*(len(S&bad)+sum(len(inc[v])>=3 for v in S))
    assert costs["shortMany"] <= 17*sigma(S)
    assert costs["high"] <= 7*sigma(U)
    assert costs["rest"] <= 22*(len(U&bad)+sigma(U))
    assert sum(len(inc[v])>=3 for v in S) <= 4+5*sig


def controls():
    tally = Counter()
    r = Random(792791)
    for i in range(1400):
        n = r.randrange(7,61)
        cap = [3,3,4,5,8][i%5]
        G = {}
        vertex(G, 0)
        for x in range(1,n):
            edge(G,x,r.choice([v for v in G if len(G[v]) < cap]))
        for _ in range(6*n):
            x,y = r.sample(range(n),2)
            if len(G[x]) >= cap or len(G[y]) >= cap or y in G[x]:
                continue
            if not path(G,x,y,3) and not path(G,x,y,7):
                edge(G,x,y)
        for root in [0, r.randrange(n)]:
            inspect(G, root, tally)
    # The tight paired-horizontal motif activates the external flag.
    G = {}
    for x,y in [(0,1),(1,2),(1,3),(2,4),(2,5),(3,6),(3,7),(4,6),(5,7),
                (6,7),(4,8),(5,9)]:
        edge(G,x,y)
    assert not forbidden(G)
    inspect(G, 0, tally)
    assert tally["flags"] and tally["otherTriangles"]
    print("Rooted controls", dict(sorted(tally.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    local_table()
    controls()
