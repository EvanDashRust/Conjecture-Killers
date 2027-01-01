"""Finite controls for repeating the short reflections and the fork charge."""
from itertools import combinations, product
from math import gcd
from random import Random


def repeated():
    checks = tight = possible = 0
    for w in range(1 << 16):
        def f(i):
            return (w >> (i % 16)) & 1
        for q in (4, 8):
            for margin in (0, 1):
                # Work with the open interval in each small cell.
                start = 1+margin
                def cost(n):
                    return sum(f(t) == f(2*a+4-t) for a in range(0,n,4)
                               for t in range(a+start, a+5-start))
                a = cost(q)
                b = cost(2*q)
                d = sum(f(t) == f(2*q-t) for t in range(start,2*q+1-start))
                assert b <= 2*a+2*d
                checks += 1
                tight += b == 2*a+2*d
                possible += b > 2*a
    assert possible
    print("binary cell recursions", checks, "tight", tight, "need extra errors", possible)


def majority():
    rng = Random(215310)
    checked = changes = dense = 0
    for d in (1,2,3,4,6,7,10,12,19):
        for n in (24,48,96):
            width = n*d
            for _ in range(20):
                # Periodic part and sparse noise, possibly on both sides.
                seed = [rng.randrange(2) for _ in range(d)]
                word = bytearray(seed[i % d] for i in range(14*width+1))
                noisy = []
                for _ in range(rng.randint(0,n//18)):
                    i = rng.randrange(len(word))
                    word[i] ^= 1
                    noisy.append(i)
                shifts = sorted({0} | set(rng.sample(range(-width,width+1,d),n)))
                shiftset = set(shifts)
                m = len(shifts)
                g = gcd(*shifts)
                assert g*(m-1) <= 2*width
                lo,hi = 2*width,12*width
                # Bitset comparison of each actual discrete translate.
                raw = int.from_bytes(word, "little")
                mask = (1 << (8*(hi-lo+1)))-1
                def sample(offset):
                    return (raw >> (8*(lo+offset))) & mask
                A = max((sample(0)^sample(s)).bit_count() for s in shifts)
                if m <= 10*A+1:
                    continue
                h = []
                for t in range(lo+width,hi-width+1):
                    # The only nonperiodic terms are at changed sites.
                    a = m*seed[t % d]
                    for b in set(noisy):
                        if b-t in shiftset:
                            a += word[b]-seed[b % d]
                    assert min(a,m-a) <= 2*A
                    h.append(int(2*a > m))
                assert h[g:] == h[:-g]
                edits = sum(a != b for a,b in zip(h,word[lo+width:hi-width+1]))
                assert edits <= 2*A
                agreement = sum(word[i] == word[lo+hi-i]
                                for i in range(lo+width,hi-width+1))
                assert agreement+4*A >= 1+2*((hi-lo-2*width)//(2*g))
                checked += 1
                changes += edits
                dense += m >= 90
    print("rounded cells",checked,"corrected sites",changes,"large shift sets",dense)


def guards():
    # Exhaust the local indicator possibilities at the two arguments.
    valid = bad = triples = 0
    for a,b,c,d in product((0,1),repeat=4):
        # a left guard at t, b center price at either argument, c right
        # reflected guard at t', d left guard at t'.
        if a*b or b*c or d*c:
            continue
        zeroes = int(a+b == 0)+int(b+c == 0)+int(d+c == 0)
        assert int(a == d) <= zeroes
        valid += 1
        bad += a == d
        triples += a == d and zeroes == 3
    assert triples
    positions = 0
    for P in (256,512,1024):
        for n in range(1,P//32+1):
            for i,j in combinations(range(-n,n+1),2):
                if j-i > n:
                    continue
                for left in (3*P//2, 2*P-1-n):
                    for right in (3*P//2,2*P-1-n):
                        assert left < 2*P-(j-i) and right < 2*P-(j-i)
                        assert 2*P-right-j <= 9*P//16 and left-i >= 23*P//16
                q = P
                while q >= 32*(n+1):
                    assert 2*n+2+i >= 1 and 2*n+2-j >= 1
                    assert q-2*n-2+i <= 3*P//2 and q-2*n-2-j <= 3*P//2
                    q //= 2
                positions += 1
    print("guard patterns",valid,"failures requiring a hole",bad,"position pairs",positions)


def stages():
    # Compare promotion totals and the k-th term in the geometric tail.
    for N in range(1,160):
        for j in range(1,24):
            total = sum((j+i)**2*2**(N-i) for i in range(N+1))
            assert total <= (2*j*j+4*j+6)*2**N
    print("dyadic square losses",159*23)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    guards()
    repeated()
    majority()
    stages()
