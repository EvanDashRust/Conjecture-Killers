"""Small finite checks of long_private_service.md.
All graphs and path prices in this script are ordinary unit-edge ones."""
from collections import Counter
from itertools import combinations

out = Counter()

def bits(a):
    while a:
        b = a & -a
        a ^= b
        yield b

def lengths(E, s, t, blocked=0):
    avail = 0
    def go(x, seen, depth):
        nonlocal avail
        if x == t:
            avail |= 1 << depth
            return
        for b in bits(E[x] & ~seen):
            go(b.bit_length()-1, seen|b, depth+1)
    go(s, blocked|1<<s, 0)
    return {b.bit_length()-1 for b in bits(avail)}

def adjacent(n, pairs):
    A = [0]*n
    for i,j in pairs:
        A[i] |= 1<<j
        A[j] |= 1<<i
    return A

def squarefree(A):
    return all((u&v).bit_count()<=1 for u,v in combinations(A,2))

# One fresh middle can be essential to an H-H path opened by a fold.
# Vertices 0,1 are internal, 2 is fresh, 3,4 are separate old labels.
A = adjacent(5, [(0,1),(0,2),(1,2),(0,3),(1,4)])
assert squarefree(A)
assert lengths(A,3,4)=={3,4} and lengths(A,3,4,1<<2)=={3}
assert not squarefree(adjacent(4, [(0,1),(0,2),(1,2),(0,3),(1,3)]))
out["fold via a fresh contact"] += 1

# At most four internal vertices, so the only possible dyadic cycle is C4.
for n in range(1,5):
    pairs = list(combinations(range(n),2))
    full = (1<<n)-1
    for mask in range(1<<len(pairs)):
        F = adjacent(n, [e for j,e in enumerate(pairs) if mask>>j&1])
        seen = 1
        for _ in range(n):
            for i in range(n):
                if seen>>i&1:
                    seen |= F[i]
        if seen!=full or not squarefree(F):
            continue
        for contact_count in [2,3]:
            from itertools import product
            for tips in product(range(1,1<<n),repeat=contact_count):
                if any(F[i].bit_count()+sum((v>>i)&1 for v in tips)<3 for i in range(n)):
                    continue
                A = F + list(tips)
                for j,v in enumerate(tips,n):
                    for i in range(n):
                        if (v>>i)&1:
                            A[i] |= 1<<j
                if not squarefree(A):
                    continue
                out["eligible folded systems"] += 1
                if contact_count==2:
                    assert lengths(A,n,n+1)&{2,4}
                    out["single fresh contact"] += 1
                    continue
                a,b,y=n,n+1,n+2
                D = lengths(A,a,b,1<<y)
                if len(D)!=1 or min(D)<3:
                    continue
                ap = lengths(A,a,y,1<<b)&{2,4}
                bp = lengths(A,b,y,1<<a)&{2,4}
                if max(A[a].bit_count(),A[b].bit_count())==1:
                    assert ap and bp
                else:
                    assert max(len(ap),len(bp))>=2
                out["two exact fresh contacts"] += 1

for gap in range(33):
    for p in (1,2,4,8,16,32):
        for q in (1,2,4,8,16,32):
            if gap==0 and p==q:
                continue
            T=256
            left, right = {p,T-p},{gap+q,T+gap-q}
            assert len(left|right)>=(3 if gap else 4)
            out["paired placements"] += 1

for n in sorted(out):
    print(n,out[n])
