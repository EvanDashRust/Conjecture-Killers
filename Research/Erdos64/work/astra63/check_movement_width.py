"""Finite independent tests of the parity reserve and repeated positions."""
from random import Random


def addtable(bits, choices):
    result = 0
    for v in choices:
        result |= bits << v
    return result


def test():
    rng = Random(27753)
    count = 0
    for T in (2, 3, 4, 7, 11, 19, 27, 40):
        for _ in range(40):
            n = rng.randint(51*T, 75*T)
            bits = 1
            p = lo = hi = 0
            for j in range(n):
                u = rng.randrange(1, T)
                delta = rng.randint(1, min(2, T-u))
                if j % 6:
                    v = {1, u, u+delta, T}
                else:
                    v = {u, u+delta}
                bits = addtable(bits, v)
                p += u
                lo += min(v)
                hi += max(v)
            lo += 10*T*T
            hi -= 10*T*T
            lo += (lo-p) % 2
            assert lo <= hi
            nfree = 1+(hi-lo)//2
            mask = ((1 << (2*nfree))-1)//3 << lo
            assert mask & bits == mask
            count += nfree
    return count


def phase():
    rng = Random(9364174)
    tests = 0
    for _ in range(1200):
        n = 170
        T, P = rng.randint(2, 10), rng.randint(2, 16)
        data = []
        H = F2 = 0
        for i in range(n):
            if not rng.randrange(4):
                u = rng.randint(1, 5000)
                H += u
                F2 += 2*u
                continue
            u = rng.randint(1, T-1)
            e = rng.randint(0, u)
            a = rng.randint(1, P)
            b, D = rng.randint(1, u), rng.randint(u+1, T)
            w = D-b
            xs = list(range(F2//2, F2//2 + (w+1)//2))
            data.append((H, F2, xs, a, e, u, b, D))
            H += u
            F2 += b+D
        for r in (0, 1):
            marked = [(y, i) for i, (h, f, xs, a, e, *_) in enumerate(data)
                      if (h+e+a) % 2 == r for y in xs]
            assert all(y < z for (y, _), (z, _) in zip(marked, marked[1:]))
            for _ in range(30):
                p, q = sorted(rng.sample(range(len(marked)), 2))
                y, i = marked[p]
                z, j = marked[q]
                if i == j:
                    continue
                h, f, _, a, e, u, b, D = data[i]
                k, g, _, aa, ee, *_ = data[j]
                assert (a+u-e + k-h-u + aa+ee) % 2 == 0
                twice = 2*(a+u-e + aa+ee) + g-f-b-D
                assert abs(twice-2*(z-y)) <= 2*(2*P+6*T+2)
                B = sum(row[-1]-row[-2] for row in data[i+1:j])
                assert B >= q-p-2*T
                tests += 1
    return tests


if __name__ == "__main__":
    print("covered same-parity integer sums", test())
    print("phase and center comparisons", phase())
