"""Integer controls for pair_interval_sweep.md. No limit claims are tested."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random

stats = Counter()
rng = Random(640052)


def v2(n):
    return (n & -n).bit_length() - 1


def period(g):
    v = v2(g)
    m = g >> v
    t = 1
    while (2**t-1) % m:
        t += 1
    assert t <= g
    return t


for g in range(1, 129):
    t = period(g)
    v = v2(g)
    eligible = {pow(2, k, g) for k in range(v, v+t)}
    assert len(eligible) == t
    for e in range(v, v+2*t):
        residue = pow(2, e, g)
        for steps in range(5):
            scale = e+8*t
            assert pow(2, scale-steps*t, g) == residue
        stats["periodic_exponents"] += 1
    for arm in range(1, 513):
        if (2*arm) % (1 << v) == 0 and not (arm & (arm-1)):
            assert 2*arm % g in eligible
            stats["eligible_arm_prices"] += 1
        if g <= 2:
            assert 2*arm % g in eligible
            stats["small_step_arbitrary_prices"] += 1

# One test at every residue-compatible scale division with small N.
# Include all pairs of extreme integer positions in the subcells.
for N in (8, 16, 32, 64, 128, 256):
    for w in range(1, 33):
        D = N*w//2
        jump = N//2-3
        cells = set()
        for j in range(jump):
            a, b = j, j+jump
            assert a not in cells and b not in cells
            cells.update((a, b))
            for u in (a*w, (a+1)*w-1):
                for v in (b*w, (b+1)*w-1):
                    assert 4*D <= N*(D-(v-u)) <= 8*D
                    stats["subcell_extremes"] += 1
        assert N-jump <= N//2+3

# Check on small menus without invoking the cited sumset theorem.
def add(A, B):
    return {a+b for a in A for b in B}


def menus(m):
    return [{0, *group} for t in range(m+1)
            for group in combinations(range(1, m+1), t)]


for X in menus(5):
    multiple = {0}
    for r in range(1, 6):
        multiple = add(multiple, X)
        signs = add(multiple, {-a for a in multiple})
        for Y in menus(5):
            assert len(add(X, Y))**(2*r) >= len(Y)**(2*r-1)*len(signs)
            stats["packet_steps"] += 1

# The two connections can have unequal prices with common residues.
for g in range(1, 25):
    v = v2(g)
    for exponent in range(max(1, v), max(1, v)+min(5, period(g))):
        arm = 2**(exponent-1)
        starts, terms = [0], []
        for i in range(100):
            width = g*rng.randint(3, 8)
            cut = g*rng.randint(0, width//g)
            front, back = cut+arm, width-cut+arm
            menu = (0, 2*g, 3*g, g*rng.randint(5, 8))
            assert gcd(*menu) == g
            assert front+back-width == 2**exponent
            terms.append((width, front, back, menu))
            starts.append(starts[-1]+width+g*rng.randint(0, 3))
        for i in range(0, 50, 5):
            inc = 1
            w, _, back, _ = terms[i]
            for j in range(i+1, len(terms)):
                _, front, _, X = terms[j]
                base = starts[j]-starts[i]+back-w+front
                assert base % g == pow(2, exponent, g)
                for D in (2**x for x in range(2, 18)):
                    if D < base or D > base+inc.bit_length()-1:
                        continue
                    if D % g != base % g:
                        assert not (inc >> (D-base)) & 1
                    elif D >= base+g*8 and D <= base+inc.bit_length()-1-g*128:
                        assert (inc >> (D-base)) & 1
                        stats["exact_representation_hits"] += 1
                nxt = 0
                for n in X:
                    nxt |= inc << n
                inc = nxt
                stats["endpoint_pairs"] += 1
assert stats["exact_representation_hits"] > 100

for k, v in sorted(stats.items()):
    print(k, v)
