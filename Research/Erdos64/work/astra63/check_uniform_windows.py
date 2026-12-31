"""Finite bookkeeping for uniform_windows.md. Standard Python only."""
import random
from itertools import product


def ad(a, b):
    return {x+y for x in a for y in b}


def sums(L):
    a = {0}
    for b in L:
        a = ad(a, b)
    return a


def trial(rng):
    n = rng.randint(1, 25)
    child = [[] for _ in range(n)]
    for i in range(1, n):
        child[rng.randrange(i)].append(i)
    costs = [rng.randint(1, 6) for _ in range(n)]
    menus = [None]*n
    for i in reversed(range(n)):
        alt = {x+costs[i] for x in sums(menus[j] for j in child[i])}
        # Add genuine alternatives in this finite tree at arbitrary lower prices.
        menus[i] = alt | {rng.randint(1, max(alt)) for _ in range(4)}
    p = max(menus[0])
    antichain = set()
    threshold = rng.randint(0, 9)
    states = [(0, [])]
    for i in reversed(range(n)):
        if max(menus[i]) <= threshold:
            continue
        antichain.difference_update(child[i])
        antichain.add(i)
        current = [menus[j] for j in antichain]
        R = sum(map(max, current))
        assert R >= states[-1][0]
        assert {p-R+s for s in sums(current)} <= menus[0]
        states.append((R, current))
    step = max(b[0]-a[0] for a,b in zip(states, states[1:]+[(p, [])]))
    for a in range(p):
        R, terms = next(st for st in reversed(states) if st[0] <= p-a)
        assert p-R <= a+step
        ini = [min(s) for s in terms]
        right = rng.randint(p-R+sum(ini), p)
        rem = right-(p-R)-sum(ini)
        for i, M in enumerate(terms):
            inc = min(rem, max(M)-ini[i])
            ini[i] += inc
            rem -= inc
        assert rem == 0
        true = sums({x for x in M if x <= t} for M,t in zip(terms,ini))
        assert true and a <= p-R+min(true) <= p-R+max(true) <= right
    return p


def main():
    rng = random.Random(6489)
    tests = sum(trial(rng) for _ in range(300))
    print('integer target cuts', tests)
    n = rev = 0
    for p, q in product(range(2,40), repeat=2):
        for t in range(1, min(p,q)//2+1):
            for z in range(p+q-t+1):
                u = z
                if u > p+q-2*t:
                    u = p+q-z-t
                    rev += 1
                x = min(p-t, u)
                y = u-x
                assert 0 <= x <= p-t and 0 <= y <= q-t
                assert x+y == z or p+q-(x+y+t) == z
                n += 1
    print('target intervals', n, 'reversed', rev)


if __name__ == '__main__':
    main()
