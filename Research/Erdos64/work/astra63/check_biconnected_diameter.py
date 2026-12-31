"""Additional controls for biconnected_diameter and its two counting lemmas."""
from random import Random
from math import gcd
from collections import Counter
rng = Random(8225813)
cnt = Counter()


def power(t):
    return t >= 4 and t & (t-1) == 0


for a in range(56):
    for b in range(a,56):
        for p in (1,2,4,8,16,32):
            for q in (1,2,4,8,16,32):
                if (a,p)==(b,q):
                    continue
                P, Q = {a+p,a-p+128}, {b+q,b-q+128}
                assert len(P|Q)>=3
                if P & Q:
                    assert power(p+q+b-a)
                    cnt['image_collisions'] += 1
                cnt['paired_offers'] += 1


for _ in range(320):
    x=y=0
    crosses = []
    for i in range(15):
        a,b = rng.choice([(0,1),(1,0),(1,1),(0,0),(3,2),(3,0),(0,4)])
        u,v = rng.randint(x,x+a),rng.randint(y,y+b)
        p = rng.randint(2,12)
        prefix = u-x+v-y
        tot = a+b
        left,right = p+prefix,p+tot-prefix
        assert left+right-tot == 2*p
        crossed = [(0,u)] + [(2+i,k) for k in range(1,p)] + [(1,v)]
        for A,B,F,R,cross in crosses:
            path = (cross + [(1,j) for j in range(B+1,v+1)]
                    + list(reversed(crossed))[1:-1]
                    + [(0,j) for j in range(u,A,-1)])
            assert len(path) == len(set(path))
            assert len(path) == R+(x+y-F)+left
            cnt["cap_cycles"] += 1
            cnt["stationary"] += int(A==u or B==v)
        x,y=x+a,y+b
        crosses.append((u,v,x+y,right,crossed))

# Exact arithmetic under changed references, varying bounded gcd.
for g in range(1,2001):
    c = 1 << rng.randint(g.bit_length(),g.bit_length()+8)
    A = 1 << 2400
    for j in range(g+1):
        if A%g == 2*c%g:
            break
        A //= 2
    else:
        raise AssertionError(g)
    for _ in range(8):
        v = rng.randint(1024,8192)
        B = rng.randint(2,32)
        # Difference of station origins in half units.
        yy = 2*A+rng.randint(-2*B,2*B)
        b = ((yy-v*g)//2)//g*g + (2*c)%g
        assert b <= A <= b+v*g and (A-b)%g==0
        cnt['residue_hits']+=1

for _ in range(1000):
    H = rng.randint(4,15)
    V = 1
    g = rng.randint(1,H)
    X = 0
    for i in range(2*H):
        while True:
            A = {rng.randrange(H+1) for _ in range(5)}
            if gcd(*(a-min(A) for a in A))==1:
                break
        T = 0
        for a in A:
            T |= V << (g*a)
        V = T
        X += rng.randrange(H*g+1)
    assert V & (V << g)
    zero = (V&-V).bit_length()-1
    assert abs(zero-X) <= 2*g*H**2
    cnt["packets"] += 1

for k in sorted(cnt):
    print(k,cnt[k])
