"""Finite checks of local_path_cut. Only the standard library is used."""
from random import Random

rng = Random(515064)


def grouped_bins():
    checks = 0
    for s in range(1, 65):
        for a in range(1, s+1):
            for n in range(s, 2*s+2):
                k = (n+a-1)//a
                sizes = [(i+1)*n//k - i*n//k for i in range(k)]
                assert k*a <= 4*s and a//2 <= min(sizes) <= max(sizes) <= a
                col = [i % 2 for i in range(k)]
                if k % 2:
                    col[k-1] = 2
                if k > 1:
                    assert all(col[j-1] != col[j] for j in range(k))
                checks += 1
    print("balanced bins and three-color tests", checks)


def projected_counts():
    n = 0
    for s in range(1, 40):
        for k in range(2*s, 500):
            assert 4*(s+k) <= 16*k
            n += 1
    print("projected high-price bounds", n)


def path_intervals():
    tests = 0
    for _ in range(600):
        record = []
        for _ in range(rng.randrange(1, 8)):
            lo = rng.randrange(1, 8)
            hi = rng.randrange(lo, lo+20)
            r = rng.randrange(1, hi+1)
            record.append((lo, hi, r))
        v = rng.randrange(40)
        cost = 9*v
        possible = {v}
        rsum = v
        for lo, hi, r in record:
            cost += max(0, 8*(2*lo-hi)+r)
            possible = {p+d for p in possible for d in range(lo, hi+1)}
            rsum += r
        assert max(possible)-min(possible)+1 == len(possible)
        assert max(0, 8*(2*min(possible)-max(possible))+rsum) <= cost
        tests += 1
    print("through interval tests", tests)


def grouped_flow():
    # Hyperedges record exactly a path's vertices and its endpoint groups.
    # Compare exact packing and covering sizes on small graphs with overlap.
    tests = 0
    for _ in range(1200):
        n = rng.randrange(3, 10)
        A = [rng.randrange(3) for i in range(n)]
        B = [rng.randrange(3) for i in range(n)]
        adj = [set() for i in range(n)]
        for i in range(n):
            for j in range(i):
                if rng.randrange(4) == 0:
                    adj[i].add(j)
                    adj[j].add(i)
        paths = set()

        def extend(i, mask):
            mask |= 1 << i
            if B[i]:
                paths.add(mask | (1 << (n+1+B[i])))
                return
            for j in adj[i]:
                if not A[j] and not mask & (1 << j):
                    extend(j, mask)

        for i in range(n):
            if A[i]:
                extend(i, 1 << (n+A[i]-1))
        if not paths:
            continue
        two = any(x & y == 0 for x in paths for y in paths)
        hit = (1 << (n+4))-1
        for x in paths:
            hit &= x
        # Two source groups bound both optima.
        assert two == (hit == 0)
        tests += 1
    print("exact grouped path packing versus cut", tests)


if __name__ == "__main__":
    grouped_bins()
    projected_counts()
    path_intervals()
    grouped_flow()
