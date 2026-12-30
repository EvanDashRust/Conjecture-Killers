"""Local replacement bookkeeping on synthetic set systems."""
from itertools import product
from random import Random

rng = Random(64521)


def packing(bank):
    best = []

    def go(i, free, chosen):
        nonlocal best
        if len(chosen) + len(bank)-i <= len(best):
            return
        if i == len(bank):
            best = chosen
            return
        if free & bank[i] == bank[i]:
            go(i+1, free ^ bank[i], chosen+[bank[i]])
        go(i+1, free, chosen)

    go(0, -1, [])
    return best


def local():
    touched = interior = checks = 0
    for _ in range(1500):
        n = rng.randint(9, 28)
        bank = [sum(1 << i for i in rng.sample(range(n), rng.randint(3, 8)))
                for _ in range(rng.randint(3, 18))]
        opt = packing(bank)
        h = rng.randint(0, n//3)
        cut = sum(1 << i for i in rng.sample(range(n), h))
        avail = ((1 << n)-1) ^ cut
        # A qualifying component is not allowed to touch a short member.
        # Close across every selected set missing the cut.
        active = avail & ~sum(mask for mask in opt if mask.bit_count() <= 4)
        while True:
            old = active
            for m in bank:
                if not (m & cut) and m & active and m & ~active:
                    active &= ~m
            if active == old:
                break
        repl = packing([m for m in bank if m & active == m])
        k = sum(1 for m in opt if m & active == m)
        ell = sum(1 for m in opt if m.bit_count()>4 and m & cut)
        assert len(repl) <= k+ell and ell <= h
        checks += 1
        touched += ell
        interior += k
    print("replacement tests, cut and interior totals", checks, touched, interior)


def inequalities():
    n = m = 0
    for A, K, h, k in product([1,2,31,100], [4,7,53,1000], range(120), range(120)):
        R = 4*A*(K+1)
        if k*R <= A*(h+K*(k+h)+1):
            assert k <= h
        n += 1
    for R, x, z in product([4, 20, 71, 5000], range(200), range(400)):
        unpaid = (x+R*z)//(2*R)
        assert unpaid-z <= x//(2*R)
        m += 1
    print("rank and quota tests", n, m)


if __name__ == "__main__":
    local()
    inequalities()
