"""Run python -B shared_anchor_cut_check.py. Pure standard library."""
from fractions import Fraction
from itertools import combinations


def trials(n):
    extras = [(u,v) for u,v in combinations(range(n),2) if v-u >= 2]
    full = (1 << n)-1
    masks = range(full+1)
    tests = levels = labels = 0
    for choice in range(1<<len(extras)):
        adj = [((1<<i)|(1<<(i+1))|(1<<i)//2)&full for i in range(n)]
        for j,(u,v) in enumerate(extras):
            if choice >> j & 1:
                adj[u] |= 1<<v
                adj[v] |= 1<<u
        closed = [0]*(full+1)
        for S in range(1,full+1):
            closed[S] = closed[S&(S-1)] | adj[(S&-S).bit_length()-1]
        for row in range(1<<(n-2)):
            M = (row<<1) | 1 | (1<<(n-1))
            if M == full:
                continue
            labels += 1
            for error in (0,1):
                A = max(Fraction(I.bit_count(),error+(closed[I]^I).bit_count())
                        for I in range(1,full+1) if not I&M)
                for Q in masks:
                    R = M & ~Q
                    while closed[R] & ~(R|Q):
                        R = closed[R] & ~Q
                    eligible = full ^ R
                    # Every S separated by Q is a subset of eligible.
                    assert eligible.bit_count() <= (1+A)*Q.bit_count()+A*error
                    tests += 1
                prev = M
                while prev != full:
                    after = closed[prev]
                    assert (1+A)*(n-after.bit_count()) <= A*(n-prev.bit_count()+error)
                    assert after != prev
                    levels += 1
                    prev = after
    return labels, tests, levels


if __name__ == "__main__":
    out = [trials(n) for n in (3,4,5)]
    print("Marked graphs, cut tests, layer steps", tuple(map(sum,zip(*out))))
