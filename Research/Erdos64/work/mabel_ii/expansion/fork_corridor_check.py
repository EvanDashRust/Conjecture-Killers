"""Coordinate and price controls for fork_corridor. Synthetic, without avoidance."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

rng = Random(307802)
counts = Counter()


def rail_cases():
    for example in range(150):
        left = right = total = 0
        steps = []
        for i in range(rng.randrange(5, 17)):
            genuine = example % 2 == 0
            u = rng.randrange(2 if genuine else 1, 14)
            a = rng.randrange(1, u) if genuine else rng.randrange(0, u+1)
            b = u-a
            da = rng.randrange(a if genuine else a+1)
            db = rng.randrange(b if genuine else b+1)
            heights = tuple(sorted(rng.sample(range(2, 16), 3)))
            x = left+da
            y = right+db
            steps.append((x, y, total, u, da+db, heights))
            left += a
            right += b
            total += u
        assert max(Counter(a+b for a, b, *_ in steps).values()) <= 2
        for i, j in combinations(range(len(steps)), 2):
            x, y, f, u, d, A = steps[i]
            z, w, g, v, e, B = steps[j]
            shift = g+e-f-d
            assert shift == (u-d) + (g-f-u) + e == z-x+w-y
            if z == x or w == y:
                counts["shared contacts"] += 1
            for a, b in product(A, B):
                # Two arms and the actual closed intervals on the two rails.
                loop = ([("left", k) for k in range(x, z+1)]
                        + [(j, k) for k in range(1, b)]
                        + [("right", k) for k in range(w, y-1, -1)]
                        + [(i, k) for k in range(1, a)])
                assert len(loop) == a+b+shift == len(set(loop))
                counts["simple pair cycles"] += 1
        # At a real marker cut both suffixes into the child have positive length.
        # Only the single-pair calculation makes sense for arbitrary shared tips.
        path = []
        side = 0
        last = 0
        charged = 0
        for i, step in enumerate(steps):
            if i+1 < len(steps):
                # Use the all-distinct support for the simultaneous free path.
                if any(steps[i+1][j] == step[j] for j in (0, 1)):
                    continue
            end = step[side]
            path += [("rail", side, k) for k in range(last, end+1)]
            path += [("arm", i, k) for k in range(1, max(step[-1]))]
            charged += max(step[-1])
            side ^= 1
            last = step[side]
        path.append(("rail", side, last))
        assert len(path)-1 >= charged and len(path) == len(set(path))
        counts["whole list free path" if genuine else "thinned free path"] += 1
        if genuine:
            assert charged == sum(max(row[-1]) for row in steps)
    # A second direct visit to a stationary left tip in a zigzag repeats it.
    assert len(set([("l", 0), ("r", 0), ("r", 3), ("l", 0)])) == 3


def select():
    for k in [4, 7, 20]:
        for q in [10, 15, 24]:
            assert 3 + F(2, (1 << (q-2)) - 1) < 5
            for _ in range(50):
                top = rng.randrange(10, 3000)
                seq = []
                p, pos = top, 0
                while p > 1:
                    step = min(rng.randrange(1, 24), p-1)
                    x = pos+rng.randrange(step+1)
                    price = rng.randrange(1, p+1)
                    m = rng.randrange(1, price+1)
                    seq.append((p, price, x, m))
                    pos += step
                    p -= step
                bins = {}
                by_band = Counter()
                total = loss = F(0)
                for p, price, x, m in seq:
                    weight = F(m, p)**(q-1)
                    if weight < F(1, p*p):
                        loss += weight
                        continue
                    total += weight
                    a = 1 << (p.bit_length()-1)
                    t = 1 << (price.bit_length()-1)
                    j = a.bit_length()-t.bit_length()
                    assert j >= 0 and t << j == a
                    cell = a, t, (price-t)*k//t, x*k//t
                    bins.setdefault(cell, []).append((x, price))
                    by_band[a] += weight
                assert loss < 2
                M = 0
                for cell in bins.values():
                    xs = [x for x, _ in cell]
                    s = min(v for _, v in cell)
                    assert (max(xs)-min(xs))*k <= s
                    assert max(v for _, v in cell)*k <= (k+1)*s
                    assert len(cell) <= 2*len(set(xs))
                    M = max(M, len(set(xs)))
                assert max(by_band.values(), default=0) <= 80*M*k**2
                assert total <= top.bit_length()*80*M*k**2
                counts["price bands"] += len(by_band)
                counts["ray selections"] += 1


def finite_intervals():
    from itertools import chain
    for mask in range(1, 2**9):
        B = [i+1 for i in range(9) if mask >> i & 1]
        g = max((v-u for u, v in zip(B, B[1:])), default=0)
        for w in [g, g+1, g+5]:
            l, extra = 2, 5
            prices = set(chain.from_iterable(range(l+x+extra, l+x+extra+w+1)
                                              for x in B))
            assert max(prices)-min(prices)+1 == len(prices)
            assert max(prices)-2*min(prices) == w-l+max(B)-2*min(B)-extra
            counts["pair interval checks"] += 1


if __name__ == "__main__":
    rail_cases()
    select()
    finite_intervals()
    for key, val in sorted(counts.items()):
        print(key, val)
    print("OK")
