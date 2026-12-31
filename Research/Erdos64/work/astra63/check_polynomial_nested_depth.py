"""Finite checks for polynomial_nested_depth; all generated graphs are synthetic."""
from math import gcd
from random import Random
from itertools import combinations

rng = Random(639831)


def check_parity():
    tested = dense = odds = mixed = 0
    for case in range(90):
        n = 10 if case % 5 == 0 else (4500 if case % 5 == 1 else 350)
        # Every summand has excess cardinality at least max/4.
        beta = .25
        theta = beta / 4
        menus = [(1, 2, 3), (1, 3, 5), (1, 2, 4), (2, 4), (1, 3),
                 (1, 3, 5, 7), (1, 2, 3, 5, 6)]
        if case % 3 == 0:
            menus = [a for a in menus if all(x & 1 for x in a)]
            odds += 1
        if case % 3 == 1:
            menus = [(1, 2, 4), (2, 4), (1, 3, 5)]
            mixed += 1
        values = [rng.choice(menus) for _ in range(n)]
        got = 1
        L = H = T2 = u = 0
        for a in values:
            assert (len(a) - 1) >= beta * a[-1]
            assert gcd(*(x-a[0] for x in a)) in (1, 2)
            new = 0
            for x in a:
                new |= got << x
            got = new
            T2 += a[0] + a[-1]
            u += a[len(a) // 2]
            H = max(H, a[-1])
            L += a[-1]
        # Exercise a stronger loss on this finite menu family so the
        # sample interval is nonvacuous at manageable list sizes.
        radius = theta * L/2 - 10 * H
        if radius > 0:
            dense += 1
        for x in range(max(0, int(T2 / 2 - radius) - 1), int(T2 / 2 + radius) + 2):
            if abs(2*x - T2) <= 2*radius and (x-u) % 2 == 0:
                assert (got >> x) & 1
                tested += 1
    print("parity-price checks", tested, "positive windows", dense,
          "odd-only", odds, "mixed", mixed)


def clocks():
    tests = pairs = sparse = 0
    for _ in range(500):
        F = X2 = 0
        previous = []
        marks = {}
        for i in range(80):
            card = rng.randrange(1, 15)
            A = sorted(rng.sample(range(1, 30), card))
            u = A[len(A)//2]
            p = rng.randrange(1, 30)
            a = rng.randrange(u+1)
            lam2 = A[-1]+A[0] if i % 2 else 2*u
            if lam2 < 2:
                continue
            for k in range((lam2+1)//2):
                pt = X2 + 2*k
                assert X2 <= pt < X2 + lam2
                j = pt // 2
                marks[j] = marks.get(j, 0) + 1
                assert marks[j] <= 2
                tests += 1
            for F0, X0, p0, a0, u0, lam0 in previous[-6:]:
                reference = p0+u0-a0 + F-F0-u0 + p+a
                center2 = 2*(p0+u0-a0) + X2-X0-lam0 + 2*(p+a)
                assert (reference % 2 == 0) == ((F0+p0+a0-F-p-a) % 2 == 0)
                assert abs(center2-(X2-X0)) <= 8*30
                pairs += 1
            previous.append((F, X2, p, a, u, lam2))
            F += u
            X2 += lam2
        D = 1024
        J = set(range(D//4, 3*D//4))
        bad = set(rng.sample(sorted(J), 19))
        # The grid test needs no probabilistic origin.
        t = next(i for i in range(D//4, D//2)
                 if all(i+k*D//8 not in bad for k in range(3)))
        colors = [rng.randrange(2) for _ in range(3)]
        i, j = next((i,j) for i,j in combinations(range(3), 2) if colors[i] == colors[j])
        assert (j-i)*D//8 in (D//8, D//4)
        assert t+i*D//8 in J and t+j*D//8 in J
        sparse += 1
    print("half-unit positions", tests, "cap parity pairs", pairs,
          "sparse three-position tests", sparse)


def topology():
    # Generate explicit ordinary-like chains with a choice of zero
    # identifications or unit bridges in each inner chain. An opening
    # K4 minus its marker or a two-way fork supplies each outer raw.
    fixtures = cuts = pairs = deep = high = 0
    for _ in range(50):
        E = set()
        raws = []
        joins = []
        n = 0

        def fresh():
            nonlocal n
            n += 1
            return n-1

        def edge(u, v):
            e = tuple(sorted((u, v)))
            assert u != v and e not in E
            E.add(e)

        def node(x, y, depth):
            root = len(raws)
            raws.append(None)
            lo = n
            if depth == 0 or rng.randrange(2):
                a, b = fresh(), fresh()
                for i in (x, y):
                    for j in (a, b):
                        edge(i, j)
                if depth == 0:
                    edge(a,b)
            else:
                a, b = x, y
                edge(a,b)
            if depth > 0:
                k = rng.randrange(1,4)
                branch = rng.randrange(k)
                left = a
                for j in range(k):
                    if j == 0:
                        unit = (a == x) or rng.randrange(2)
                    else:
                        unit = rng.randrange(2)
                    if unit:
                        u = fresh()
                        edge(left,u)
                    else:
                        u = left
                    unit = j+1 < k or b == y or rng.randrange(2)
                    v = fresh() if unit else b
                    child = node(u,v,depth-1 if j == branch else 0)
                    joins.append((root, child))
                    left = v
                if left != b:
                    edge(left,b)
            raws[root] = ({x,y} | set(range(lo,n)), x,y)
            return root

        q = fresh()
        x = fresh()
        y = fresh()
        node(x,y,rng.randrange(2,7))
        edge(q,x); edge(q,y)
        F = [0]*n
        for x,y in E:
            F[x] |= (1<<y)
            F[y] |= (1<<x)
        assert F[q].bit_count() == 2
        assert all(v.bit_count() >= 3 for v in F[1:])
        high += any(v.bit_count() > 3 for v in F)
        parent = {j:i for i,j in joins}
        depth = {}
        for j in range(len(raws)):
            depth[j] = 0 if j not in parent else depth[parent[j]]+1
            if j in parent:
                assert raws[j][0] < raws[parent[j]][0]
        univ = (1<<n)-1
        shores = []
        for f,g in combinations(sorted(E),2):
            for a,b in (f,g):
                F[a] ^= (1<<b)
                F[b] ^= (1<<a)
            seen, todo = 1<<q, 1<<q
            while todo:
                bit = todo & -todo
                todo ^= bit
                fresh_mask = F[bit.bit_length()-1] & ~seen
                seen |= fresh_mask
                todo |= fresh_mask
            for a,b in (f,g):
                F[a] ^= (1<<b)
                F[b] ^= (1<<a)
            if seen == univ:
                continue
            V = {j for j in range(n) if not (seen>>j)&1}
            assert sum(bool(F[j] & seen) for j in V) == 2
            shores.append((V,(f,g)))
        shores.sort(key=lambda a: -len(a[0]))
        fixtures += 1
        cuts += len(shores)
        for i,(U,uv) in enumerate(shores):
            # A bypass equivalent to disjoint port membership can
            # be tested directly in the outer-minus-inner induced graph.
            ports = [j for j in U if any(j in e for e in uv)]
            assert len(ports) == 2
            steps = {i:0}
            for j in range(i+1,len(shores)):
                V = shores[j][0]
                if not V < U:
                    continue
                best = 0
                for k,l in steps.items():
                    W,cut = shores[k]
                    if not V < W:
                        continue
                    a,b = [p for p in W if any(p in e for e in cut)]
                    free = W - V
                    stack = [a] if a in free else []
                    seen_set = set(stack)
                    while stack:
                        a = stack.pop()
                        for u in free - seen_set:
                            if (F[a]>>u)&1:
                                seen_set.add(u)
                                stack.append(u)
                    best = max(best, l+int(b in seen_set))
                steps[j] = best
                count = sum(1 for R,a,b in raws if V <= R <= U and a not in V and b not in V)
                assert best <= count
                pairs += 1
                deep += best > 1
    print("synthetic raw trees", fixtures, "with high joins", high, "physical shores", cuts,
          "nested pairs", pairs, "depth at least two", deep)


if __name__ == "__main__":
    check_parity()
    clocks()
    topology()
