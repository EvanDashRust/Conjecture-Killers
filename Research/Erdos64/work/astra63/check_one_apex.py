"""Small controls for positive_matching.md, apex_packet.md and sparse_apex_gains.md."""
from itertools import product, combinations
from math import gcd
from random import Random


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def arms():
    # Include the one-foot folds and the exact length-three core.
    choices = [(1,)] + [tuple(range(i, 2*i+2)) for i in range(1, 17)] + [(2,3)]
    for offers in product(choices, repeat=3):
        assert any(dyadic(b-a+x+y) for a,b in combinations(range(3),2)
                   for x in offers[a] for y in offers[b])
    print("three consecutive offers:", len(choices)**3)


def interlace():
    scans = drops = 0
    # One local node. The chosen ends in the left half are 0,1,2.
    # Take four right sites with arbitrary nonempty partner sets, even overlapping.
    for ranges in product([tuple(4+i for i in range(4) if mask >> i & 1)
                            for mask in range(1,16)], repeat=3):
        scans += 1
        floor = None
        signatures = []
        kept = []
        for x,ys in enumerate(ranges):
            if floor is not None and max(ys)>floor:
                y=max(ys)
                # Choose positive passage prices through different off-path groups.
                p, r = 2, 2
                rev = x-left+y-floor-p-r
                signature = (floor-left-p)+(y-x-r)-rev
                assert signature == 2*(floor-x)>0
                signatures.append(signature)
                drops += 1
            else:
                kept.append(ys)
            if floor is None or min(ys)<floor:
                floor = min(ys)
                left = x
        assert all(a>b for a,b in zip(signatures, signatures[1:]))
        assert all(min(a)>=max(b) for a,b in zip(kept, kept[1:]))
    print("cut scans, strictly decreasing signatures:", scans, drops)


def through():
    # The specified crossing may use the other contact on either rail.
    # Realize each position as a separate vertex, including all such visits.
    paths = 0
    for contacts in product(range(4),repeat=4):
        rail = [[],[]]
        groups = []
        for i,c in enumerate(contacts):
            pair = []
            for j in range(2):
                pts = [(j,i,k) for k in range(1+((c>>j)&1))]
                rail[j].extend(pts)
                pair.append(pts)
            groups.append(pair)
        for chosen in ((0,1),(2,3),(0,1,2,3),(1,2)):
            for mask in range(1<<(2*len(chosen))):
                way = []
                side = start = 0
                for order,i in enumerate(chosen):
                    entry = groups[i][side]
                    exit_ = groups[i][1-side]
                    end = rail[side].index(entry[0])
                    assert end>=start
                    way.extend(rail[side][start:end])
                    way.extend(entry if mask>>(2*order)&1 else entry[:1])
                    way.append(("rung",i))
                    way.extend(exit_ if mask>>(2*order+1)&1 else exit_[-1:])
                    side = 1-side
                    start = rail[side].index(exit_[-1])+1
                way.extend(rail[side][start:])
                assert side==0 and way[0]==rail[0][0] and way[-1]==rail[0][-1]
                assert len(set(way))==len(way)
                paths += 1
    print("simple first-to-last crossing layouts:",paths)


def residues():
    cases = 0
    for h in range(2,13,2):
        wanted = set(range(0,h,2))
        menus = [tuple(i for i in range(1,h) if mask>>(i-1)&1)
                 for mask in range(1<<(h-1))]
        menus = [a for a in menus if gcd(h,*a) in (1,2)]
        for mask in range(1,1<<h,2):
            have = {i for i in range(h) if mask>>i&1}
            if wanted <= have:
                continue
            fixed = {j for j in range(h) if all((i+j)%h in have for i in have)}
            assert all(any(a not in fixed for a in m) for m in menus)
            cases += len(menus)
    print("even-residue growth inputs:", cases)


def coupled():
    g = Random(64)
    hits = 0
    for _ in range(300):
        xs = sorted(g.sample(range(300), 80))
        ys = sorted(g.sample(range(500,800),80), reverse=True)
        gains = []
        same = g.randrange(70)
        for i in range(0,len(xs),2):
            j = i+1
            a = g.randint(0,same)
            p,q = (ys[i]-xs[i]-a,ys[j]-xs[j]-(same-a))
            gain = p+q+ys[i]-ys[j]-(xs[j]-xs[i])
            assert gain==2*(ys[i]-xs[j])-same
            gains.append(gain)
        assert all(a>b and (a-b)%2==0 for a,b in zip(gains,gains[1:]))
        # Compare arithmetic predictions with independent sums.
        h = 2*g.randint(1,12)
        length = h*g.randint(15,40)
        shifts = [h]* (length//h)
        for _ in range(14):
            x = h*g.randint(1,length//h)
            length += x
            shifts.append(x)
        reachable = 1
        for value in shifts:
            reachable |= reachable<<value
        expected = ((1<<(length+h))-1)//((1<<h)-1)
        assert expected==reachable
        hits += 1
    print("gain lists and exact progression extensions:", hits)


if __name__=="__main__":
    assert __debug__
    arms()
    interlace()
    through()
    residues()
    coupled()
