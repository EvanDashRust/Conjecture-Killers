"""Physical ring iteration and arithmetic checks for protected_switches.md."""
from collections import Counter
from itertools import product
from random import Random
from math import log, sqrt

R = Random(654109)
C = Counter()


def edges(P):
    return {tuple(sorted(e)) for e in zip(P, P[1:])}


def wire(E, z):
    H = {}
    for x,y in E:
        H.setdefault(x, []).append(y)
        H.setdefault(y, []).append(x)
    assert all(len(a) == 2 for a in H.values())
    assert z <= H.keys()
    p = [min(z)]
    while len(p) == 1 or p[-1] != p[0]:
        u,v = H[p[-1]]
        p.append(v if len(p)>1 and p[-2] == u else u)
    return p[:-1] if len(p) == len(H)+1 else None


def generate():
    n = 470
    E = orig = edges(list(range(n))+[0])
    z = {0,1,3}
    static = set(z)
    used = set()
    nxt = n
    ops = []
    for step in range(5):
        slots = R.choice((1,2,4))
        for trial in range(800):
            W = wire(E,z)
            starts = sorted(R.sample(range(len(W)-10),slots))
            if any(t-s<11 for s,t in zip(starts, starts[1:])):
                continue
            parts = [W[s:s+R.randrange(5,11)] for s in starts]
            sites = set(sum(parts,[]))
            if sites & (z|used):
                continue
            break
        else:
            raise AssertionError()
        tips = sum(([p[0],p[-1]] for p in parts),[])
        groups = {1:[([0],[(0,1)])],
                  2:[([0,1],[(0,2),(1,3)])],
                  4:[([0,2],[(0,5),(1,4)]),([1,3],[(2,7),(3,6)])]}[slots]
        for indices, pairs in groups:
            A = set().union(*(edges(parts[i]) for i in indices))
            B = set()
            for i,j in pairs:
                add = R.randrange(3)
                B.update(edges([tips[i],*range(nxt,nxt+add),tips[j]]))
                nxt += add
            assert A <= E and A <= orig and not B & E
            support = set(x for pair in A|B for x in pair)
            assert len(A) > len(B) and not support & used
            ops.append((A,B))
            E = (E-A)|B
            used.update(support)
            z.update(tips)
        assert wire(E,z)
        C["step_"+str(slots)] += 1
    for bits in product((0,1),repeat=len(ops)):
        T = orig.copy()
        saving = 0
        for b,(A,B) in zip(bits,ops):
            if b:
                T.difference_update(A)
                T.update(B)
                saving += len(A)-len(B)
        W = wire(T,static)
        assert not all(bits) or W
        assert (0,1) in T
        if W:
            assert len(W) == n-saving and len(set(W))==len(W)
            C["connected"] += 1
        else:
            C["separate"] += 1


for _ in range(160):
    generate()
for i in range(9, 76):
    # Work in logarithms at intentionally very large scales.
    for _ in range(90):
        ln = float(10**i)
        gap = ln**R.uniform(.1,.75)
        lu = ln**R.uniform(.1,.75)
        cost = ln*.013
        J = sqrt(ln)+gap+lu
        l = int(log(cost/(200*J),200))
        if l <= 0:
            continue
        end = cost/200**l
        assert end >= 200*J*(1-1e-9)
        assert lu+log(1+8*l) < end/40
        assert log(4*l)+gap < end/40
        for j in range(l):
            a = cost/200**j
            assert log(4)-a/120 < -a/200
            assert a >= end
            C["scale_steps"] += 1
        C["scales"] += 1
for name, total in sorted(C.items()):
    print(name,total)
