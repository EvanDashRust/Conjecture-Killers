"""Finite checks of interrupted_alignment.md, without graph inference."""
from itertools import product
from random import Random


def collision_checks():
    n = 0
    for j in range(3,18):
        H = 2**j
        S = H*128
        evens = [2**k for k in range(2,j+1)]
        odds = [2**k+1 for k in range(1,j)]
        # Each move in X,Y below is (image shift, cost used at that site).
        units = [(-1,1),(1,1)]
        primary = units + [(shift,p) for p in evens for shift in (p,S-p)]
        extra = [(S-q,q) for q in odds]
        for xs, ys in ((primary,primary),(extra,primary)):
            for (a,c),(b,d) in product(xs,ys):
                gap = abs(a-b)
                if gap == 0:
                    continue
                total = c+d+gap
                if total & (total-1):
                    assert gap % 2 or gap >= S-H
                    total -= 2
                assert total >= 4 and total & (total-1) == 0
                n += 1
    print("Pair-image equations", n)


def coordinate_checks():
    r = Random(20261229)
    count = 0
    for q in (3,4,11,41):
        for _ in range(24):
            data = []
            for i in range(30*q):
                if r.random() < 0.4:
                    data.append((2,0))
                else:
                    data.append((r.randrange(1,28),r.choice((1,1,1,2))))
            singles = [i for i, (u,d) in enumerate(data) if d==1]
            plains = [i for i,(u,d) in enumerate(data) if not d]
            pairs = set()
            firsts = set()
            omit = set()
            for i in range(0,len(singles)-q+1,q):
                g = singles[i:i+q]
                n,a,b = min((sum(x < j < y for j in plains),x,y)
                            for x,y in zip(g,g[1:]))
                firsts.add(a)
                pairs.update((a,b))
                omit.update(j for j in plains if a < j < b)
            assert (q-1)*len(omit) <= len(plains)
            x = block = drops = ones = 0
            seen = []
            for i,(u,d) in enumerate(data):
                if d==2 or i in firsts:
                    block += 1
                ref = u+d if d==2 or i in pairs else u+(d and u%2)
                if d==0 and i not in omit:
                    seen.append((x,block,drops,ones))
                x += ref
                drops += ref-u
                ones += d==1
            for i,(x,b,r1,t) in enumerate(seen):
                for y,c,r2,w in seen[i+1:]:
                    if (y-x)%2 or b != c:
                        assert r2-r1 >= 2
                    if b == c:
                        assert w-t <= 2*q
                    count += 1
    print("Intervening movement checks",count)


def constants():
    for L in range(1,1000):
        q = 100*L
        assert (q-1)-2-4*L >= (q-1)/2
    print("Absorption checks",999)


if __name__ == "__main__":
    collision_checks()
    coordinate_checks()
    constants()
