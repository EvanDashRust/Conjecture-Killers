"""Numerical and route checks for physical_chain_prices.md. Python 3.10+."""
from itertools import product
from random import Random


def period_check():
    tests = 0
    for a in range(1, 257):
        q = a & -a
        for j in range(16):
            twice = 2 << j
            if twice % q:
                continue
            for first in [j+1, j+7, j+45, j+200]:
                assert any(pow(2, k, a) == twice % a
                           for k in range(first, first+a))
                tests += 1
    print("power residue windows", tests)


def grouping():
    # V = marked variable, E = exact nonbridge, B = bridge, U = ordinary.
    cases = 0
    for n in range(1, 10):
        for w in product("VEBU", repeat=n):
            boundaries = [-1]+[i for i, x in enumerate(w) if x in "UV"]+[n]
            leaders = []
            isolated = 0
            for j in range(1, len(boundaries)):
                left, right = boundaries[j-1]+1, boundaries[j]
                if right == left:
                    continue
                if right == left+1 and w[left] == "B":
                    isolated += 1
                else:
                    leaders.append((left, right))
            assert isolated <= w.count("U")+w.count("V")+1
            picked = []
            for j, (lo, hi) in enumerate(leaders[:-1]):
                if "V" not in w[hi:leaders[j+1][0]]:
                    picked.append((lo, hi))
            assert len(leaders) <= len(picked)+w.count("V")+1
            for (_, end), (start, _) in zip(picked, picked[1:]):
                assert "U" in w[end:start]
            cases += 1
    print("link words", cases)


def sums():
    rng = Random(611)
    tests = 0
    for _ in range(200):
        bound = rng.randint(6, 30)
        menus = []
        for i in range(rng.randrange(1, 2*bound+2)):
            h = rng.randint(5, bound)
            low = rng.randint(1, (h-3)//2)
            a = rng.randrange(low, h)
            menus.append({low, h, a, a+1})
        join = rng.randrange(len(menus)+1)
        S = {join}
        for B in menus:
            S = {u+v for u in S for v in B}
        x = y = join
        for i, B in enumerate(menus):
            if i < bound:
                a = min(z for z in B if z+1 in B)
                x += a
                y += a+1
            else:
                x += min(B)
                y += max(B)
        assert set(range(x, y+1)) <= S
        assert (2*x-y)-(2*min(S)-max(S)) <= 2*bound**2
        tests += 1
    print("independent interval charges", tests)


period_check()
grouping()
sums()
