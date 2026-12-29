"""Local finite arithmetic checks for bounded_span_rails.md."""
from fractions import Fraction
from itertools import combinations, product
from math import ceil


def spacing():
    count = 0
    for T0, C1, K in product((1, 2, 3, 7, 31, 67), (1, 5, 10), (2, 8, 32)):
        M = ceil(4*C1+32)
        for t in (K, 4*K):
            for margin in (0, 1, 13):
                gap = M*T0*t + margin
                for alpha in ([1, 2, 3, 8] if T0 == 1 else [Fraction(1,T0)]):
                    for diff in range(-2*t+1, 2*t):
                        for correction in (2, K, 2*K):
                            ideal = Fraction(alpha*gap, 2)
                            # diff represents twice the child's displacement from D.
                            delta = ideal - Fraction(diff, 2) - correction
                            if delta.denominator != 1:
                                continue
                            assert 0 <= delta <= alpha*gap-C1*K
                            count += 1
    return count


def density():
    count = 0
    for n in range(1, 900):
        for loss in (0, 1, n//32):
            if 32*loss > n:
                continue
            for T,K in product((1,2,5,10,64), (2,8,128)):
                num = 7*n-54*loss-72*K-18-36*T
                assert max(0, num)*10 >= (n-1)*18 - 1800*K*T
                count += 1
    return count


def removal():
    count = 0
    # The abstract positions are the marks. Loss units can be inside
    # a mark or in a gap. Use a stronger threshold for nontrivial tiny cases.
    for n in range(1, 8):
        for losses in product((0, 1), repeat=2*n-1):
            bad = [(i,j) for i in range(n) for j in range(i,n)
                   if 3*sum(losses[2*i:2*j+1]) > j-i+1]
            bad.sort(key=lambda p:p[0]-p[1])
            selected=set()
            removed=set()
            for i,j in bad:
                r=set(range(i,j+1))
                if not selected.isdisjoint(r):
                    continue
                selected |= r
                removed |= set(range(max(0,i-len(r)),min(n,j+1+len(r))))
            assert all(set(range(i,j+1))<=removed for i,j in bad)
            assert len(removed)<=9*sum(losses)
            count += 1
    return count

def reserve():
    count=0
    for T in range(1,8):
        amounts = list(combinations(range(1,T+1),2))
        for n in range(1,4):
            for pairs in product(amounts,repeat=n):
                s=set(range(T+1))
                for pair in pairs:
                    s={x+y for x in s for y in pair}
                assert len(s)==max(s)-min(s)+1
                assert min(s)==sum(p[0] for p in pairs)
                assert max(s)==T+sum(p[1] for p in pairs)
                count+=1
    return count


def color_tests():
    count = 0
    for B in range(2, 15):
        for m in range(3, 15*B):
            for i,j in combinations(range(B+1,m-B), 2):
                p = (i-B-1)//B
                q = (j-B-1)//B
                tested = False
                for residue in range(3):
                    if residue in (p%3,q%3):
                        continue
                    if (p-residue)//3 != (q-residue)//3:
                        assert min(j-i,m-j+i) >= B
                        tested = True
                if j-i >= 2*B:
                    assert tested
                count += 1
    return count


if __name__ == '__main__':
    assert __debug__
    print('Centered spacing margins', spacing())
    print('Density deductions', density())
    print('Rank-interval removals', removal())
    print('Unit reserve tests', reserve())
    print('Opened rim pairs', color_tests())
