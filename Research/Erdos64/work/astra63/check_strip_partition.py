"""Interior-trim connection controls with synthetic free traversal costs.

X,Y mark horizontal or vertical flat portions. R is a strictly varying
portion with one interior trim of variable entry/exit rails. No geometric
existence claim is made by the modeled trim costs.
"""
from itertools import product
from random import Random


def fixture(word):
    x = y = 0
    trims = []
    for token in word:
        if token == 'X':
            x += 100
        elif token == 'Y':
            y += 100
        else:
            trims.append(((x+25,y+25), (x+75,y+75)))
            x += 100
            y += 100
    return (x,y),trims


def touch(seen, rail, a, b):
    assert a<=b
    assert a>seen[rail]
    seen[rail]=b
    return b-a


def longitudinal(length,trims,orient,start,finish):
    # A movement has cost its rail length. A turning rung costs one.
    # Every trim itself has the exact sum of its two inner lengths.
    seen = [-1,-1]
    point = (0,0)
    rail = start
    cost = 0
    for k in range(len(trims)+1):
        if k == len(trims):
            stop = length
            want = finish
        else:
            stop,other = trims[k]
            want,leave = divmod(orient[k],2)
        a,b = point[rail],stop[want]
        if rail == want:
            cost += touch(seen,rail,a,b)
        else:
            # Just before next trim, or beyond last, on R.
            x,y = [v-12 for v in stop] if k<len(trims) else [v+12 for v in point]
            assert point[0]<x<stop[0] and point[1]<y<stop[1]
            cost += touch(seen,rail,a,(x,y)[rail])
            cost += 1
            cost += touch(seen,want,(x,y)[want],b)
        if k == len(trims):
            break
        # This trim can occupy either boundary of both its rails. The
        # connection arrives at exactly its start on the input rail.
        assert seen[want] == stop[want] and seen[1-want] < stop[1-want]
        for j in (0,1):
            assert 0 < stop[j] < other[j] < length[j]
            seen[j] = other[j] - (j == leave)
        cost += sum(other)-sum(stop)
        point = other
        rail = leave
    assert seen[finish]==length[finish]
    assert seen[1-finish] < length[1-finish]
    return cost


def check(word,orient):
    length,trims = fixture(word)
    total = sum(length)
    lower = sum(sum(stop)-sum(start) for start,stop in trims)
    for s,t in [(0,0),(1,1),(1,0),(0,1)]:
        value = longitudinal(length,trims,orient,s,t)
        assert lower <= value < total
    # One cap near an opposite trim. Two disjoint caps around the first.
    first,last = trims[0][0],trims[-1][1]
    low = tuple(v-12 for v in first)
    high = tuple(v+12 for v in last)
    assert lower <= sum(high)+1 < total
    assert lower <= total-sum(low)+1 < total
    meet = tuple(v+12 for v in first)
    assert all(0 < low[j] < meet[j] < length[j] for j in (0,1))
    assert 0 < sum(low) + total - sum(meet)+2 < total


if __name__ == "__main__":
    assert __debug__
    nw = ne = flat = 0
    for n in range(1,6):
        for word in product("XYR",repeat=n):
            r = word.count("R")
            if not r:
                continue
            nw += 1
            flat += int(word[0]!='R' and word[-1]!='R')
            for orient in product(range(4),repeat=r):
                check(word,orient)
                ne += 1
    print("exhaustive words",nw,"both ends flat",flat,"free orientation systems",ne)
    rng=Random(640229)
    for _ in range(2000):
        a,b=rng.choice("XY"),rng.choice("XY")
        word=a+"".join(rng.choice("XYR") for i in range(60))+"R"+b
        orient=[rng.randrange(4) for i in range(word.count('R'))]
        check(word,orient)
    print("seeded double-flat words of length 63",2000)
