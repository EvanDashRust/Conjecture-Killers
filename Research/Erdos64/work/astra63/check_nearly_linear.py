"""Arithmetic controls for nearly_linear_prices.md."""
from random import Random


def split_receipt():
    rng = Random(613970)
    bands = parts = 0
    for _ in range(8000):
        gamma_inv = rng.randint(1, 20)
        K, T = rng.randint(1, 90), rng.randint(1, 90)
        cutoff = 200*gamma_inv*(K+T+1)
        price = rng.randint(cutoff+1, 8*cutoff)
        total = price
        seq = []
        while price >= cutoff:
            d = 1 << (price.bit_length()-1)
            step = rng.randint(1, max(3, d//(7*gamma_inv)))
            seq.append((price, d, price-step, step))
            price -= step
        assert sum(a[3] for a in seq) + price == total
        for d in sorted(set(a[1] for a in seq)):
            steps = [a for a in seq if a[1] == d]
            assert 2*d > cutoff
            assert sum(1 for a in steps if a[2] < d) <= 1
            inside = [a[3] for a in steps if a[2] >= d]
            assert sum(inside) <= d
            budget = d//(10*gamma_inv)
            seg = []
            for s in inside:
                if not seg or seg[-1]+s > budget:
                    seg.append(s)
                else:
                    seg[-1] += s
            assert all(a+b > budget for a, b in zip(seg, seg[1:]))
            assert len(seg) <= 25*gamma_inv
            for u in seg:
                if u <= budget:
                    assert d > gamma_inv*(K+u)
            bands += 1
            parts += len(seg)
    return bands, parts


def absorb():
    count = 0
    for mask in range(1, 1 << 11):
        raw = [i+1 for i in range(11) if (mask >> i) & 1]
        gap = max([1]+[x-y for x, y in zip(raw[1:], raw)])
        if max(raw) <= 2*min(raw)+1:
            continue
        for K in range(gap, gap+3):
            for ret in range(1, K+1):
                for bottom in range(1, 5):
                    actual = {ret+a+j for a in raw for j in range(bottom, bottom+K+1)}
                    assert len(actual) == 1+max(actual)-min(actual)
                    if max(raw)-2*min(raw) > K+bottom:
                        assert max(actual) > 2*min(actual)
                        assert any((x & (x-1)) == 0 for x in actual)
                    count += 1
    return count


def palette():
    # Check the depth envelope from the plain row recurrence.
    v = [0, 0]
    for k in range(2, 300):
        v.append(v[-1] + (1 << (k-2))*(v[-2]+1))
        assert 2*v[-1] <= 1 << (k*k//4+2*k)
    return len(v)


if __name__ == "__main__":
    print("bands and sections", *split_receipt())
    print("absorbed menus", absorb())
    print("plain palette thresholds", palette())
