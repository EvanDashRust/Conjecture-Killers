"""Small controls for interior_green_access. No asymptotic claim."""
from itertools import combinations, product
from random import Random


def edges(path):
    return {tuple(sorted(ab)) for ab in zip(path, path[1:])}


def proper(V, E, D):
    adj = {a: set() for a in V}
    for a, b in E:
        if a in V and b in V:
            adj[a].add(b)
            adj[b].add(a)
    stack = [(a,) for a in D & V]
    while stack:
        p = stack.pop()
        for a in adj[p[-1]].difference(p):
            if a in D:
                if a > p[0]:
                    yield p + (a,)
            else:
                stack.append(p + (a,))


def core(V, E, D):
    vs, es = D & V, set()
    for p in proper(V, E, D):
        vs.update(p)
        es.update(edges(p))
    return vs, es


def pack(paths):
    used = {0: 0}
    for w in {sum(1 << a for a in p) for p in paths}:
        for z, k in list(used.items()):
            if z & w == 0:
                used[z | w] = max(used.get(z | w, 0), k+1)
    return max(used.values())


def hit(V, paths):
    live = set().union(*map(set, paths))
    for i in range(len(V)+1):
        for X in combinations(sorted(live), i):
            if all(not set(X).isdisjoint(p) for p in paths):
                return set(X)
    raise RuntimeError


def verify(V, E, A, B, green):
    D = A | B
    def eligible(p):
        return p[0] in A or p[-1] in A
    fam = [p for p in proper(V, E, D) if eligible(p) and edges(p) & green]
    k = pack(fam)
    S = hit(V-B, [p for p in fam if p[0] in A and p[-1] in A])
    assert len(S) <= 2*k
    T, te = core(V-B-S, E, A)
    assert not te & green
    aux = te.copy()
    for p in proper(V-S, E, T | B):
        if (p[0] in B) != (p[-1] in B) and edges(p) & green:
            aux.add((p[0], p[-1]))
    routes = [p for p in proper(T | B, aux, D)
              if (p[0] in B) != (p[-1] in B)]
    S2 = hit(T | B, routes)
    assert len(S2) == pack(routes) <= k
    Z = S | S2
    assert all(Z.intersection(p) for p in fam)
    T, te = core(V-Z, E, D)
    u = T & A
    while True:
        s = {x for e in te if u.intersection(e) for x in e} - B
        if s <= u:
            break
        u |= s
    observed = [p for p in proper(V-Z, E, D) if eligible(p)]
    Q = set().union(*map(set, observed))
    E1 = set().union(*map(edges, observed))
    assert u-D <= Q
    assert all(e in E1 and e not in green for e in te if u.intersection(e))
    return bool(k), bool(S and S2), int(k >= 2)


def main():
    rng = Random(119637)
    V = set(range(5))
    edges0 = list(combinations(sorted(V), 2))
    totals = [0, 0, 0]
    for codes in product(range(3), repeat=len(edges0)):
        E = {e for e, c in zip(edges0, codes) if c}
        marked = {e for e, c in zip(edges0, codes) if c == 2}
        values = verify(V, E, {0, 1}, {2}, marked)
        totals = [a+b for a, b in zip(totals, values)]
    print("all 59049 ternary edge states on five sites, A=2 B=1", totals)
    totals = [0, 0, 0]
    for _ in range(5000):
        V = set(range(9))
        E = {e for e in combinations(sorted(V), 2) if rng.random() < .42}
        A = set(rng.sample(sorted(V), 3))
        B = set(rng.sample(sorted(V-A), 2))
        marked = {e for e in sorted(E) if rng.random() < .28}
        values = verify(V, E, A, B, marked)
        totals = [a+b for a, b in zip(totals, values)]
    print("random 5000 on nine sites, A=3 B=2", totals)
    assert min(totals) > 0
    print("totals count eligible families, two nonempty cuts, and rank at least two")


if __name__ == "__main__":
    main()
