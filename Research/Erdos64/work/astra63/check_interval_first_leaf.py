"""Small independent replay for interval_first_leaf.md.

Enumerate all trees up to a given height using exact root price sets.
For exact doubling use c=a and impose the stated isolation on every pair.
This is a check on the proof, not a substitute for the all-orders argument.
"""
from itertools import combinations_with_replacement
from fractions import Fraction
from math import ceil


def power(x):
    return x >= 4 and x & (x-1) == 0


def run(K, eta, largest, height, isolation=None):
    # Each state stores exact root returns, max lower charge,
    # min leaf depth, max(a-C*depth) for the isolation test,
    # and the minimum return among leaves of cost >=Q for each Q.
    Qs = tuple(1 << j for j in range(1,largest.bit_length()+2)
               if 1<<j > K)
    inf = float("inf")
    leaves = set()
    for a in range(1, largest+1):
        b = a if a <= K else ceil((2+eta)*a)
        leaves.add((frozenset(range(a,b+1)),a,0,a,
                    tuple(a if a>=Q else inf for Q in Qs)))
    live = leaves
    count = 0
    max_A = 0
    max_depth = 0
    for step in range(height):
        new = set(leaves)
        for (U,A,r,t,x),(V,B,s,u,y) in combinations_with_replacement(live,2):
            if isolation is not None:
                if t > isolation*(3+s) or u > isolation*(3+r):
                    continue
            if any(power(a+b+2) for a in U for b in V):
                continue
            costs = frozenset(z+1 for z in U|V)
            h = min(r,s)+1
            high = tuple(min(xa,xb)+1 for xa,xb in zip(x,y))
            mx = max(A,B)
            m = min(costs)
            assert m <= max(2*K,mx)
            if m > 2*K:
                assert max(costs) >= (2+eta)*m
            for Q,amt in zip(Qs,high):
                if mx < 2*Q and m >= Q:
                    assert amt < 2*Q and m == Q
            if eta > 0:
                assert mx <= max(2*K,2*K/eta)
            else:
                assert mx <= max(2*K,isolation*(2*K+2))
            # Formula (5) when either child is itself the maximum leaf.
            for L,R,depth in ((U,V,r),(V,U,s)):
                if mx > 2*K and depth==0 and min(L)==mx:
                    assert max(R) <= 2*min(R) - (max(L)-2*mx)
            max_A = max(max_A,mx)
            max_depth = max(max_depth,h)
            new.add((costs,mx,h,max(t,u)-(isolation or 0),high))
            count += 1
        live = new
    print(f"K={K} eta={eta} C={isolation} cap={largest} height={height}",
          f"accepted merges including repeats={count} states={len(live)}",
          f"max A among nontrivial trees={max_A} max min-depth={max_depth}")


if __name__=="__main__":
    run(2,Fraction(1,2),12,5)
    run(3,Fraction(1,3),21,4)
    run(2,Fraction(0),14,4,2)
    run(5,Fraction(1,2),26,4)
