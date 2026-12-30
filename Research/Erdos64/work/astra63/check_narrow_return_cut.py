"""Finite checks of the new local operations in narrow_return_cut.md.
Weights are synthetic. No claim about existence of the assumed narrow inputs.
"""
from itertools import combinations, permutations, product
from random import Random
from check_short_route_coverage import lists


def approach_test():
    # Stop two prefixes on the union of two routes between common tips.
    totals = 0
    for n in range(3, 8):
        A = tuple(range(n))
        for mid in permutations(A[1:-1]):
            B = (0,) + mid + (n-1,)
            graph = [set() for _ in A]
            for R in (A, B):
                for x, y in zip(R, R[1:]):
                    graph[x].add(y)
                    graph[y].add(x)
            for x, y in combinations(A, 2):
                success = False
                for i, j in ((0, n-1), (n-1, 0)):
                    for U in lists(graph, i, x):
                        if y in U or j in U:
                            continue
                        if any(set(U).isdisjoint(V) for V in lists(graph, y, j)):
                            success = True
                            break
                    if success:
                        break
                assert success
                totals += 1
    print("two disjoint approaches on shared supports", totals)


def gain_test():
    rng = Random(64)
    charges = detours = 0
    for _ in range(240):
        size = 40
        D = 1 << rng.randrange(17, 21)
        X = sorted(rng.sample(range(D//128), size))
        Y = sorted(rng.sample(range(3*D, 3*D + D//128), size), reverse=True)
        # Deliberately force repeated gains with unequal prices.
        p = [rng.randrange(5*D//4, 7*D//4) for _ in range(size)]
        savings = set()
        for i in range(1, size-2, 2):
            j = i+1
            p[j] = 3*D - p[i] - (Y[i]-Y[j]) + (X[j]-X[i])
            assert D <= p[j] < 2*D
            s = Y[i]-X[i]-p[i] + Y[j]-X[j]-p[j]
            assert s + 3*D == 2*(Y[i]-X[j])
            assert s not in savings
            savings.add(s)
            charges += 1

        for _ in range(25):
            # Use a single real trace of weighted rail edges and rung actions.
            trace = [('A', 0)]
            length = gains = 0
            for i in range(1, size):
                if trace[-1][1] == i:
                    continue
                prior = trace[-1][1]
                assert trace[-1][0] == 'A'
                length += X[i] - X[prior]
                trace.append(('A', i))
                if i%2 and i+1 < size-1 and rng.randrange(2):
                    j = i+1
                    d = rng.randrange(2)
                    trace.extend([('B', i), ('B', j), ('A', j)])
                    length += p[i] - d + Y[i]-Y[j] + p[j]
                    gains += 3*D - d
            assert len(set(trace)) == len(trace)
            assert trace[-1] == ('A', size-1)
            assert length == X[-1]-X[0]+gains
            detours += 1
    print("alternating traces", detours, "repeated gain charges", charges)


def sum_test():
    options = [{i for i in range(7) if k >> i & 1} for k in range(1, 128)]
    def add(X, Y):
        return {x+y for x in X for y in Y}
    comparisons = 0
    for X, K in product(options, repeat=2):
        assert len(add(X, K))**2 >= len(X)*len(add(K, K))
        comparisons += 1
    print("ordinary growth versus doubled set", comparisons)


if __name__ == '__main__':
    assert __debug__
    approach_test()
    gain_test()
    sum_test()
