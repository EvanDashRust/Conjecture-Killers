"""Finite controls for the all-bare expansion notes. Standard library only."""
from fractions import Fraction
from collections import defaultdict
from itertools import combinations
from math import comb
from random import Random


def budget():
    tests = 0
    # Read all sizes as integers, even at a first admitted power of two.
    for k in (0, 1, 3, 20, 128, 1999, 12000):
        for t in ((1 << k), (1 << k) + 1):
            e = 50000 + 3 * k
            while (1 << e) < (1 << 50000) * t**3 * (e+1)**3:
                e += 1
            for extra in (0, 100, 10000):
                u, L = 1 << (e+extra), e+extra+1
                W = t*L
                b, D = (1 << 150)*t*W, (1 << 60)*W
                maxH = 16*t+2
                ceilDiv = lambda x, y: (x+y-1)//y
                q = (1 << 205)*W**2
                # Separate ordinary and changing costs and use the
                # geometric sum of inverse moduli for the second.
                assert 8*L*((1 << 200)*t*W+1) + 2*(1 << 200)*W**2 <= q
                assert maxH.bit_length()+1 <= 8*L
                assert 100*t*q < u
                omitted = q + 4*t*q//3
                assert omitted <= (1 << 208)*t*W**2
                assert (omitted+16*t)*(1 << 100) < u
                assert (1 << 125)*b*W < u
                assert 20*D*(1 << 13)*t*(1 << 70) < b
                assert (1 << 20)*8*u**2*comb(16, 8)*(512*t)**8 < u**8
                assert maxH <= D//5
                for h in (1, 2, 3, 2000, 2001, maxH):
                    if h > maxH:
                        continue
                    switches = 71*(D//h)
                    assert 5*(D//h)*h >= 4*D
                    expense = (switches + h + 2)*D + 16*t+6
                    charge = (1 << 130)*W**2//h + (1 << 70)*t*W
                    assert expense <= charge
                    assert charge + 5*b <= ((1 << 200)*t*W + ceilDiv((1 << 200)*W**2, h))
                    assert (charge + 5*b + (u//((1 << 32)*t)))*((1 << 30)*t) <= u
                    assert (charge+5*D)*((1 << 36)*t) < u
                    tests += 1
                assert ((1 << 141)*W**2 << 2002)*((1 << 32)*t) < u
                # At d < u/(128t), the total separation bill is
                # strictly below |K|/(16t).
                assert ((u//(64*t))+(1 << 24)*q*L+(1 << 16)*t)*16*t < u-omitted
    print("Integer routing budget cases", tests)
    print("Period through 2000, maximum cut expense and pruning ceilings PASS")
    # Compare logarithmic and power constants on all larger dyadic
    # exponents by induction on the geometric growth of their ratio.
    assert 1 << (220000//4-50000) >= (220000+3)**3
    assert (220000+4)**12 <= 2*(220000+3)**12
    for k in (20000, 80, 54):
        assert 2*(1 << k)*(1000000+3) < 1 << (1000000//3)
    assert (1 << 20000)//64 > 201*(1 << 17003)
    assert (1 << 54) >= 3*100**6
    print("Cut licence and potential constants PASS")


def all_paths(G, x, y):
    def extend(P):
        if P[-1] == y:
            yield tuple(P)
        else:
            for v in G[P[-1]]:
                if v not in P:
                    yield from extend(P+[v])
    yield from extend([x])


def lengths():
    # Give K4 genuine arms, some with an extra branch sharing the first
    # and last edge. The alternative branches within a link can have
    # nonanchor contact points. Graphs test lengths, not dyadic avoidance.
    closures = internal = switches = fixtures = 0
    for h in range(3, 14):
        for mode in range(3):
            G = defaultdict(set)
            next_id = 4
            def add(a, b, d):
                nonlocal next_id
                P = [a]+list(range(next_id, next_id+d-1))+[b]
                next_id += d-1
                for x, y in zip(P, P[1:]):
                    assert x != y and y not in G[x]
                    G[x].add(y)
                    G[y].add(x)
            phi = [(h//2 if h%2 == 0 and i < mode else 0) for i in range(4)]
            for i, j in combinations(range(4), 2):
                d = h+(phi[i]+phi[j])%h
                if j == 3:
                    a, b = next_id, next_id+1
                    next_id += 2
                    add(i, a, 1)
                    add(a, b, d-2)
                    add(a, b, d-2+h)
                    add(b, j, 1)
                else:
                    add(i, j, d)
            for x, y in combinations(range(4), 2):
                Ps = list(all_paths(G, x, y))
                assert Ps
                for P in Ps:
                    assert (len(P)-1-phi[x]-phi[y]) % h == 0
                    assert len(set(P)) == len(P)
                    closures += 1
                for P, R in combinations(Ps, 2):
                    if len(P) == len(R):
                        continue
                    i = 0
                    while P[i] == R[i]:
                        i += 1
                    j = 1
                    while P[-j] == R[-j]:
                        j += 1
                    # Exclude pairs differing at multiple positions.
                    if set(P[i:len(P)-j+1]) & set(R[i:len(R)-j+1]):
                        continue
                    delta = abs(len(P)-len(R))
                    assert delta%h == 0
                    if P[i-1] >= 4 or P[-j+1] >= 4:
                        internal += 1
                    switches += 1
            fixtures += 1
    assert internal > 0
    # Without a common completion even the two complementary arcs
    # of a nine-cycle need not differ by a multiple of three.
    assert (8-1)%3 != 0
    print("Path fixtures", fixtures, "paths", closures, "switches", switches,
          "nonanchor contacts", internal)


def trial(rng):
    # A real rooted forest with extra comparable edges, attached chains,
    # distant charged contacts, a shared high vertex, and damaged sites.
    n = rng.randrange(25, 91)
    F = set(range(rng.randrange(1, 6)))
    U = set(range(len(F), len(F)+rng.randrange(1, 9)))
    start = len(F)+len(U)
    anchor = list(range(start, start+n))
    edges = set()
    def edge(a, b):
        assert a != b
        edges.add((min(a,b), max(a,b)))
    parent = {}
    kids = defaultdict(list)
    def append(x, a):
        parent[x] = a
        kids[a].append(x)
    def ancestors(x):
        Z = {x}
        while parent[x] is not None:
            x = parent[x]
            Z.add(x)
        return Z
    for i, v in enumerate(anchor):
        up = rng.choice(anchor[:i]) if i and rng.random() < .95 else None
        append(v, up)
        if up is not None:
            edge(v, up)
            for x in ancestors(up):
                if rng.random() < .25:
                    edge(v, x)
    at = start+n
    chains = []
    remote = {}
    marks = set()
    for _ in range(rng.randrange(8, 56)):
        p, q = rng.sample(anchor, 2)
        if rng.random() < .4:
            q = rng.choice(sorted(ancestors(p)))
        chain = list(range(at, at+rng.randrange(1, 9)))
        at += len(chain)
        previous = p
        for v in chain:
            append(v, previous)
            edge(v, previous)
            previous = v
        edge(v, q)
        if q not in ancestors(p):
            remote[chain[0]] = q
            marks.add(rng.choice(chain))
        chains.append(chain)
    for a in U:
        edge(a, rng.choice(sorted(F)))
    for i in range(1, at):
        if rng.random() < .67:
            edge(0, i)
    adj = {v:set() for v in range(at)}
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    marks.update(v for v in adj if len(adj[v]) < 3 or rng.random() < .08)
    def preorder(x):
        yield x
        for v in kids[x]:
            yield from preorder(v)
    seq = [v for x in kids[None] for v in preorder(x)]
    assert len(set(seq)) == at-len(U|F) == len(seq)
    chain_last = {x:row[-1] for row in chains for x in row}
    offset = 0
    width = rng.randrange(5, 35)
    children = [(U|F, (U & marks)|F)]
    repeated = set(F)
    while offset < len(seq):
        end = min(len(seq), offset+width)
        if seq[end-1] in chain_last:
            end = seq.index(chain_last[seq[end-1]])+1
        window = set(seq[offset:end])
        extra = F|ancestors(seq[offset])|{remote[v] for v in window & remote.keys()}
        flag = extra | ancestors(seq[end-1])
        repeated |= flag
        children.append((window|extra, flag | (window & marks)))
        offset = end
    total = 0
    present = defaultdict(int)
    fresh = set()
    for V, T in children:
        T |= V & repeated
        total += len(T)
        for v in V:
            present[v] += 1
        for v in V-T:
            assert v not in fresh
            fresh.add(v)
            assert adj[v] <= V and len(adj[v]) >= 3
    assert all(n == 1 or v not in fresh for v, n in present.items())
    assert len(present) == at
    height = max(len(ancestors(x)) for x in seq)
    assert sum(len(V) for V, T in children) <= at+len(remote)+len(children)*(height+len(F))
    assert total <= len(marks)+2*len(remote)+4*len(children)*(2*height+len(F))
    return len(fresh), len(remote), len(children)


def hierarchy(rng):
    eta = Fraction(1, rng.randrange(4, 12))
    k = 1 << rng.randrange(1, 6)
    s = rng.randrange(100, 500)
    labels = set(range(70))
    groups = []
    n = 0
    while n < 5*s*k:
        a = rng.randrange(21, s-8)
        b = min(rng.randrange(1, 7), int(eta*a))
        groups.append((a, set(rng.sample(sorted(labels), b))))
        n += a
    rows = []
    size = 0
    amount = 0
    area = set()
    for a, Y in groups:
        size += a
        amount += a
        area |= Y
        if size*k >= (len(rows)+1)*n:
            assert s <= amount <= 9*s
            rows.append((amount, area))
            amount, area = 0, set()
    assert len(rows) == k and amount == 0 and not area
    total = sum(len(Y) for a, Y in groups)
    copies = 0
    levels = 0
    while rows:
        levels += 1
        copies += sum(len(Y) for a, Y in rows)
        assert sum(a for a,Y in rows) == n
        assert all(len(Y) <= eta * a for a, Y in rows)
        assert sum(len(Y) for a, Y in rows) <= total
        rows = [(a+b, Y|Z) for (a,Y),(b,Z) in zip(rows[::2],rows[1::2])]
    assert copies <= levels*total
    return k, levels, copies


def main():
    budget()
    lengths()
    rng = Random(748791)
    n = 1000
    print("Forest trials", n, "full stars / remote ends / windows including losses",
          *map(sum, zip(*(trial(rng) for _ in range(n)))))
    print("Hierarchy trials", n, "leaves / levels / repeated names",
          *map(sum, zip(*(hierarchy(rng) for _ in range(n)))))
    print("Checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
