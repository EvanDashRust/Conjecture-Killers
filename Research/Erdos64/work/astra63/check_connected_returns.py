"""Small physical and scale controls for the connected deletion arguments."""
from fractions import Fraction
from itertools import combinations, permutations, product
from sys import version_info


def arc(c, a, b, inc):
    step = 1 if inc else -1
    return [c[(a+j*step) % len(c)] for j in range(((b-a)*step) % len(c)+1)]


def reserve():
    tested = 0
    exact = 0
    for c in range(4, 20):
        ring = list(range(c))
        for q in (3, 5, 7):
            odd = list(range(c, c+q))
            # Rotate the first contact to zero on each ring. Enumerate
            # all distinct remaining contacts and both linkage orders.
            for i, j in combinations(range(1, c), 2):
                a = [0, i, j]
                k = min(range(3), key=lambda t: (a[(t+1) % 3]-a[t]) % c)
                f = (k+1) % 3
                middle = arc(ring, a[k], a[f], False)
                assert 3*(len(middle)-1) >= 2*c
                exact += 3*(len(middle)-1) == 2*c
                for v, w in permutations(range(1, q), 2):
                    b = [0, v, w]
                    for lengths in ((1, 1, 1), (2, 3, 4)):
                        links = [[odd[b[t]], *range(c+q+4*t, c+q+4*t+lengths[t]-1),
                                  a[t]] for t in range(3)]
                        outside = links[k][:-1]+middle+links[f][-2::-1]
                        assert len(outside) == len(set(outside))
                        assert set(outside[1:-1]).isdisjoint(odd)
                        assert 3*(len(outside)-3) >= 2*c-6
                        classes = set()
                        for sign in (True, False):
                            path = arc(odd, b[f], b[k], sign)
                            walk = outside+path[1:]
                            assert walk[0] == walk[-1]
                            assert len(set(walk))+1 == len(walk)
                            classes.add((len(walk)-1) % 2)
                        assert len(classes) == 2
                        tested += 1
    assert exact
    print('three-link reserve', tested, 'both parities, tight long arcs', exact)


def tree_cases():
    # Every rooted increasing tree through seven vertices, including
    # single-vertex trees and shared arm targets.
    tested = 0
    for n in range(1, 8):
        for parents in product(*(range(i) for i in range(1, n))):
            paths = [[0]]
            for i, parent in enumerate(parents, 1):
                paths.append(paths[parent]+[i])
            for first, last in product(paths, repeat=2):
                lca = max(set(first) & set(last))
                f = first.index(lca)
                walk = list(reversed(first[f:]))+last[f+1:]
                assert len(set(walk)) == len(walk)
                assert (len(walk)-1) % 2 == (len(first)+len(last)) % 2
                assert walk[0] == first[-1] and walk[-1] == last[-1]
                tested += 1
    print('tree closures', tested)


def exponents():
    # Sample both branches of the minimum using exact rational powers.
    for delta in (Fraction(1), Fraction(1, 10**9), Fraction(1, 10**30)):
        nu = min(Fraction(1, 10**10), delta/10)
        a = nu/10**6
        xi = a/100
        assert nu-4002*a > 900*a and 1000*a-a > 900*a
        assert 1-499*a < (1-xi-a)*(1-400*a)
        assert (1-xi-a)*(1+4*a) > 1
        assert 2*xi < a/2 and nu > xi+a
        assert delta-nu > 500*a and 6*nu < 1-500*a
    print('strict exponent margins checked')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    reserve()
    tree_cases()
    exponents()
    print('PASS. These constructed hosts need not be dyadic-free.')
