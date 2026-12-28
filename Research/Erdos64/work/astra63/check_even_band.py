"""Finite interval and terminal pinning controls. Python 3, no packages."""
from itertools import combinations, combinations_with_replacement, product


def dyadic(t):
    return t >= 4 and not (t & (t - 1))


def both(P):
    return len(set(x % 2 for x in P)) == 2


def odd_tail(P):
    return min(x - min(P) for x in P if (x - min(P)) & 1)


def top(P):
    return odd_tail([-x for x in P])


def gap(P):
    return max([v - u for u, v in zip(P, P[1:])] + [0])


def sat(P):
    for c in (0, 1):
        R = [x for x in P if x % 2 == c]
        if R and R != list(range(min(R), max(R) + 1, 2)):
            return False
    return True


def add(A, B):
    return sorted({x + y for x in A for y in B})


def norm(n):
    return [[0] + [k for k in range(1, n+1) if mask >> (k-1) & 1]
            for mask in range(1, 1 << n)]


gsmall = [P for P in norm(9) if both(P) and gap(P) <= 2]
n = 0
for A, B in combinations_with_replacement(gsmall, 2):
    C = add(A, B)
    w = max(C)
    a = min(odd_tail(A), odd_tail(B))
    b = min(top(A), top(B))
    assert C == [x for x in range(w+1) if not (x < a and x % 2)
                 and not (w-x < b and (w-x) % 2)]
    assert w+2-a-b >= max(max(A), max(B))+1
    n += 1
print("Two gap-two factors:", n)
n = 0
for A in norm(9):
    if not both(A) or not sat(A):
        continue
    R = max(A)+2-odd_tail(A)-top(A)
    for B in norm(8):
        if gap(B) > R:
            continue
        C = add(A, B)
        assert sat(C)
        assert max(C)+2-odd_tail(C)-top(C) >= R+max(B)
        n += 1
print("Arbitrary menu absorption:", n)

# A single missing even price costs the sharp amount, even with a run
# proportional to the full diameter and with all shorter ring shifts.
for h in range(4, 11):
    a = 2**h-2
    v = 2**(h-2)-1
    D = 2**(h+1)
    b = 2*a+v
    e = 2*a-v+3
    A = [a] + list(range(a+2, e+1)) + list(range(e+1, b+1, 2))
    T = [x+3 for x in add(A, A)]
    assert gap(A) == 2 and sat(T)
    assert all(any(dyadic(x+j) for x in A) for j in (0, 1, 2))
    assert all(D+j in T for j in (1, 2, 3))
    assert not any(map(dyadic, T))
    E = [t for t in T if not(t & 1)]
    P, Q = min(T), max(T)
    assert min(E) == D+2 and max(E) == 2*D-2
    assert 2*(min(E)-P)+(Q-max(E)) == Q-2*P+6
    print("Synthetic A, T bounds:", h, a, b, P, Q, "even", min(E), max(E))

# One dense factor is insufficient for the full conclusion.
assert not sat(add([0, 1, 3, 5, 7, 8], [0, 2]))
print("Negative single-parity seed control passed")
