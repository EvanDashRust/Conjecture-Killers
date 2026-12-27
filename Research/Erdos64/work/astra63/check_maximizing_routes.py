"""Finite controls for maximizing_routes, majority_ears and lowest_route.

No graph or integer checks here decide the conjecture.
Python 3.10 or later with assertions enabled.
"""
from fractions import Fraction
from itertools import product

assert __debug__


def binary_masks(limit):
    for bits in range(1, 1 << (limit - 1)):
        yield {i+2 for i in range(limit-1) if bits >> i & 1}


def prefixes():
    tested = ties = translated = 0
    for A in binary_masks(13):
        b = max(A)
        prefix = [2*sum(x <= i for x in A)-i for i in range(b+1)]
        for r in range(1, b+1):
            if prefix[r] <= max(prefix[:r]):
                continue
            tested += 1
            assert r in A
            assert any(a+1 in A and a+1 <= r for a in A)
            assert all(2*sum(r-t < x <= r for x in A) > t
                       for t in range(1, r+1))
        ties += prefix.count(max(prefix)) > 1
        for i in range(2, b+1):
            j = i
            while j in A:
                gain = j - 2*i
                if gain > 0:
                    assert prefix.index(max(prefix[:j+1])) >= gain
                    translated += 1
                j += 1
    print("record tests", tested, "ties", ties, "interval witnesses", translated)


def switches():
    # The pieces remaining on the two paths may be cut apart at the
    # formal joining edge. It must remain in the used portions.
    n = eight = 0
    for seq, ears, cut in (
        ((1, 3, 2, 4), {(1, 3), (2, 4)}, {1, 3}),
        ((1, 6, 7, 4, 5, 2, 3, 8), {(1, 6), (2, 5), (3, 8), (4, 7)},
         {1, 3, 5, 7}),
    ):
        used = {tuple(sorted(edge)) for edge in zip(seq, seq[1:])}
        assert sorted(seq) == list(range(1, len(seq)+1))
        gaps = set(range(1, len(seq))) - cut
        assert used == ears | {(i, i+1) for i in gaps}
        for i in gaps:
            j = next(j for j in range(len(seq)-1)
                     if {seq[j], seq[j+1]} == {i, i+1})
            first, second = seq[:j+1], seq[j+1:]
            assert first[0] == 1 and second[-1] == len(seq)
            assert {first[-1], second[0]} == {i, i+1}
            n += 1
            eight += len(seq) == 8
    print("formal-edge positions retained", n, "on four-ear route", eight)


def charges():
    # Test the exact affine estimate on nonnegative and negative shifts.
    # Worst case is the largest u, including the boundary of the constraint.
    count = negative = 0
    for A, gamma, beta in product(
            (4, 10, 128), (Fraction(1, 100), Fraction(1, 4), Fraction(1)),
            (Fraction(1, 1024), Fraction(1, 6), Fraction(2, 5))):
        alpha = min(Fraction(3, 2)*beta, Fraction(1, 2))
        c = min(gamma/4, alpha/6)
        tau = min(Fraction(1, 8), gamma/16)
        rate = c/(2*(1+tau))
        assert 2*beta-alpha >= alpha/3 and alpha*tau <= c/2
        for W in range(0, 1024, 7):
            for u in (-W+1, 0, A+tau*W):
                if W+u < 1 or u > A+tau*W:
                    continue
                assert c*W-alpha*u >= rate*(W+u)-(alpha+rate)*A
                count += 1
                negative += u < 0
    print("signed advance tests", count, "negative translations", negative)


def tokens():
    # All rooted ordered attachment patterns, parents in increasing
    # construction order. Some have unary nodes and zero local debit.
    nr = largest = 0
    for n in range(2, 9):
        for parent in product(*(range(i) for i in range(1, n))):
            children = [[] for _ in range(n)]
            for i, v in enumerate(parent, 1):
                children[v].append(i)
            for mode in range(3):
                w = [0]*n
                for i in reversed(range(n)):
                    w[i] = (3 + (i*5) % 7 if not children[i] else
                            sum(w[j] for j in children[i]) + ((mode*i) % 5))
                M = w[0]+1
                for b in (2, 3, 4, 6):
                    kept = [i for i in range(n) if (w[i]+1)*(1<<b) > M]
                    H = 0
                    for i in kept:
                        costs = [w[v]+1 for v in children[i]]
                        H += sum(costs)-max(costs, default=0)
                    assert H <= 2*M*(3+b)
                    nr += 1
                    largest = max(largest, H)
    print("weighted subtree cuts", nr, "largest nonleading sum", largest)


if __name__ == "__main__":
    prefixes()
    switches()
    charges()
    tokens()
