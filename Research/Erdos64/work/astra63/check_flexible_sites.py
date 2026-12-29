"""Finite sanity checks for FlexibleSites.md, with no external dependencies."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


def inc3(xs):
    a = b = float("inf")
    for x in xs:
        if x < a:
            a = x
        elif x < b:
            b = x
        else:
            return True
    return False


def pattern(xs):
    return any(inc3(y for y in xs[i+1:] if y < x)
               or inc3(y for y in xs[:i] if y > x) for i, x in enumerate(xs))


def rank_test():
    for n in range(3, 9):
        absent = 0
        for xs in permutations(range(n)):
            if pattern(xs):
                continue
            absent += 1
            for q in range(1, n):
                left = [y for y in xs[:q] if y >= q]
                right = [y for y in xs[q:] if y < q]
                assert len(left) == len(right)
                assert not inc3(left) and not inc3(right)
        print("n, missing pivot among all permutations:", n, absent)


def links(n, rng):
    X, Y = [[0] for _ in range(2)]
    for j in range(n+1):
        X.append(X[-1] + rng.randrange(1, 5))
        Y.append(Y[-1] + rng.randrange(1, 5))
    # Use even rail gaps and bare rungs, so all cross-pair colors agree.
    return [[2*x for x in row] for row in (X, Y)]


def route(perm, steps, paths):
    n = len(perm)
    price = 0
    vertices = set()
    for start, seq, end in paths:
        side, i = start
        trace = [start]
        for j in list(seq) + [None]:
            k = end[1] if j is None else (j if side == 0 else perm[j-1])
            if k != i:
                direction = 1 if k > i else -1
                trace.extend((side, pos) for pos in range(i+direction, k+direction, direction))
                price += abs(steps[side][k] - steps[side][i])
            i = k
            if j is not None:
                side ^= 1
                i = j if side == 0 else perm[j-1]
                trace.append((side, i))
                price += 1
        assert (side, i) == end
        assert len(trace) == len(set(trace))
        assert vertices.isdisjoint(trace)
        vertices.update(trace)
    return price


def crossing(start):
    i, j, k = range(start+1, start+4)
    return [[i], [j], [k], [i, j, k]]


def layouts(rng):
    count = 0
    for _ in range(100):
        for double in (False, True):
            n = 8 if double else 4
            L, R = 0, n+1
            perm = [4,1,2,3] + ([8,5,6,7] if double else [])
            steps = links(n, rng)
            for flip in (0,1):
                # Flip the physical second rail while preserving the logical order.
                p = [n+1-y if flip else y for y in perm]
                YL, YR = (R,L) if flip else (L,R)
                ending1 = (0,R) if double else (1,YR)
                ending2 = (1,YR) if double else (0,R)
                t = []
                for opt in crossing(1):
                    fixed = [1,6] if double else [1]
                    varying = opt + ([5] if double else [])
                    t.append(route(p, steps, [((0,L), fixed, ending1),
                                             ((1,YL), varying, ending2)]))
                assert t[3]+t[1]-t[0]-t[2] == 2 and all(x % 2 == 0 for x in t)
                count += 4
                t = [route(p, steps, [((0,L), seq, (1,YR))]) for seq in crossing(1)]
                assert t[3]+t[1]-t[0]-t[2] == 2 and all(x % 2 for x in t)
                count += 4
                t = [route(p, steps, [((0,L), seq, (0,R))])
                     for seq in ([], [2,3], [3,4], [2,4])]
                assert t[1]+t[2]-t[3]-t[0] == 2 and all(x % 2 == 0 for x in t)
                count += 4
        p = [3,2,1]
        steps = links(3, rng)
        t = [route(p, steps, [((0,0), [], (0,4)), ((1,0), [], (1,4))])]
        for i, j in ((1,2), (2,3), (1,3)):
            t.append(route(p, steps, [((0,0), [i], (1,4)), ((1,0), [j], (0,4))]))
        assert t[1]+t[2]-t[3]-t[0] == 2 and all(x % 2 == 0 for x in t)
        count += 4
    print("explicit local layouts, price identities in groups of four:", count)


def components(pairs, vertices):
    par = {v:v for v in vertices}

    def root(x):
        while x != par[x]:
            x = par[x]
        return x

    for a,b in pairs:
        par[root(a)] = root(b)
    return len({root(x) for x in vertices})


def states(xs):
    if len(xs) == 2:
        return [((xs[0], xs[1]),)]
    a,b,c,d = xs
    return [((a,b),(c,d)), ((a,c),(b,d)), ((a,d),(b,c))]


def reference(rng):
    supports = pairs = 0
    for _ in range(50):
        n = 6
        p = list(range(n))
        q = rng.sample(p, n)
        es = list(zip(p,p[1:])) + list(zip(q,q[1:]))
        prices = [rng.randint(1,40) for e in es]
        ref = defaultdict(lambda: rng.randint(1, 100))
        values = {}
        for mask in range(1, 1 << len(es)):
            inc = defaultdict(list)
            used = set()
            for j, (a,b) in enumerate(es):
                if (mask >> j) & 1:
                    used.add(j)
                    inc[a].append(j)
                    inc[b].append(j)
            if any(len(cols) % 2 for cols in inc.values()):
                continue
            if components([es[j] for j in used], inc.keys()) != 1:
                continue
            possible = []
            for rec in product(*(states(cols) for cols in inc.values())):
                if components([pair for opt in rec for pair in opt], used) > 1:
                    continue
                possible.append(sum(ref[v,opt] for v,opt in zip(inc.keys(),rec)))
            assert possible
            values[frozenset(used)] = min(possible) + sum(prices[j] for j in used)
        for S,T in combinations(values, 2):
            err = sum(prices[j] for j in S^T) + 10*100*len(S^T)
            assert abs(values[S] - values[T]) <= err
            pairs += 1
        supports += len(values)
    print("connected even supports, comparisons of minimum tour costs:", supports, pairs)


def centers(rng):
    trials = 0
    for _ in range(500):
        types = []
        for i in range(rng.randint(1, 6)):
            a = 2*rng.randint(10, 40)
            c = 2*rng.randint(10, 40)
            d = rng.randint(-5, 7)
            types.append((a, a+d, c, c+2-d))
        used = Counter(rng.choices(types, k=rng.randrange(4, 25)))
        center = radius = 0
        sums = {0}
        for vals, count in used.items():
            a,b,c,d = vals
            center += (a+c+1)*(count//2) + a*(count%2)
            radius += count//2
            for _ in range(count):
                sums = {x+y for x in sums for y in vals}
        assert set(range(center-radius, center+radius+1, 2)) <= sums
        trials += 1
    print("paired reference intervals checked against complete sums:", trials)


if __name__ == "__main__":
    rng = Random(64129487)
    rank_test()
    layouts(rng)
    reference(rng)
    centers(rng)
