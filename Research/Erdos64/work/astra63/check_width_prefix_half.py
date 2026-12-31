"""Exact arithmetic controls for width_prefix_half.md. No graph or limit certification."""
from itertools import product
from random import Random

def suffix_check():
    tested = 0
    for u in range(2, 4000):
        D = 1 << (u-1).bit_length()
        for b in (1, 2, 4, 7):
            if 64*b*8 >= u:
                continue
            h = D-u
            lo, hi, Q = (b, 2*b, D) if h >= 8*b else (32*b, 64*b, 2*D)
            for r in range(lo, hi+1):
                left = Q-2*r-u
                assert 1 <= left <= u and u-left+1 >= b
                assert left+u == 2*(Q//2-r)
                assert 2*(b//3) <= u-left
                tested += 1
    return tested

def row_check():
    tested = 0
    for n in range(1, 12):
        for word in product((0,1), repeat=n):
            if not word[-1]:
                continue
            prefix = [0]
            for v in word:
                prefix.append(prefix[-1]+2*v-1)
            u = prefix.index(max(prefix))
            for m in (u,n):
                error2 = max(prefix[:m+1])-prefix[m]
                for left in range(1,m+1):
                    tail = word[left-1:m]
                    both = sum(a*b for a,b in zip(tail,reversed(tail)))
                    neither = sum((1-a)*(1-b) for a,b in zip(tail,reversed(tail)))
                    assert neither <= both+error2
                    tested += 1
    return tested

def sum_check():
    tested = 0
    rng = Random(310126)
    for _ in range(800):
        data = []
        for _ in range(rng.randint(1,4)):
            a = sorted(set(rng.choices(range(1,35), k=8)))
            t = rng.randint(a[0],a[-1])
            data.append((a,t))
        u = rng.randint(0,len(data)+1)
        T = u+sum(t for _,t in data)
        whole = {u}
        f_children = 0
        for a,t in data:
            whole = {x+y for x in whole for y in a}
            f_children += sum(x<=t for x in a)-1
        f = sum(x<=T for x in whole)-1
        assert f >= f_children
        if len(data)==1 and u==2:
            for q in (1,2,4,8,16,32):
                if q < T and q not in whole:
                    assert sum(x<=T for x in whole|{q})-1 >= f_children+1
        tested += 1
    return tested

def fork_check():
    # Codes 0,1 retain x on just one choice. Code 2 retains it on both.
    checked=0
    for codes in product((0,1,2), repeat=7):
        counts = [0]*4
        for bits in product((0,1),repeat=3):
            idx=0
            hits=0
            for b in bits:
                if codes[idx] != 2:
                    if codes[idx] != b:
                        break
                    hits += 1
                idx = 2*idx+1+b
            for i in range(hits+1):
                counts[i] += 1
        for i, num in enumerate(counts):
            assert num*2**i <= 8
        checked += 1
    return checked

def truncations():
    total=0
    for r,s,d in product(range(1,10),range(1,10),range(1,5)):
        for D in (4,8,16,32):
            if D <= max(r,s)+d or D > r+s+d:
                continue
            a,b = D-1-d-s,D-1-d-r
            tail = r-a
            assert tail == s-b and tail > 0
            for masks in product((0,1,2), repeat=tail):
                left = [a+1+j for j,v in enumerate(masks) if v==1]
                right = [s-j for j,v in enumerate(masks) if v==2]
                assert not any(x+y+d==D for x in left for y in right)
                assert a+b <= r+s-2*(len(left)+len(right))
                total += 1
    return total

if __name__ == "__main__":
    print("two-scale suffix placements:", suffix_check())
    print("binary row and suffix counts:", row_check())
    print("independent prefix additions:", sum_check())
    print("adaptive fork histories:", fork_check())
    print("complementary simultaneous truncations:", truncations())
    print("PASS: arithmetic checks only")
