"""Local arithmetic and path tests for short_polygon_returns.md."""
from itertools import product
from math import gcd
from collections import Counter

if not __debug__:
    raise RuntimeError("enable assertions")

count = Counter()
for gaps in (2,4):
    for sizes in product(range(2,10), repeat=gaps):
        m = sum(sizes)
        corners = [sum(sizes[:i]) for i in range(gaps)]
        chords = list(zip(corners[:gaps//2], corners[gaps//2:]))
        for i,g in enumerate(sizes):
            s = corners[i]
            A = {(s+k)%m for k in range(1,g)}
            L = set(range(m))-A-{s,(s+g)%m}
            for a,l in product(A,L):
                assert (a-l)%m not in [1,m-1]
                usable = 0
                for u,v in chords:
                    if l in (u,v): continue
                    x,y = (a,l) if u<a<v else (l,a)
                    if not (u<x<v and not u<y<v): continue
                    h,k = v-u,m-v+u
                    j,r = x-u,(u-y)%m
                    assert 1<=j<h and 1<=r<k
                    totals = j+r,h+k-j-r,j+1+k-r,h-j+1+r
                    assert totals[2]+totals[3]==sum(totals[:2])+2
                    assert gcd(*(t-totals[0] for t in totals)) in (1,2)
                    usable += 1
                assert usable
                count['crossing pairs'] += 1
            count['gap tests'] += 1

# Two private cells between the same actual two labels. Routes may
# orient oppositely and may use the entire interior of the other cell.
def limb(c, side, length):
    return [(c, side, i) for i in range(length)]


for lengths in product(range(1,8),repeat=4):
    (a,b,c,d) = lengths
    for reverse in (True,False):
        left,right = limb(0,0,a),limb(0,1,b)
        other = limb(1,0,c)[::-1]+[(1,2,0)]+limb(1,1,d)
        if reverse:
            other.reverse()
        ret = left+['A']+other+['B']+right[::-1]
        assert len(ret)==len(set(ret))==sum(lengths)+3
        assert (set(ret[1:-1]) & {left[0],right[0]})==set()
        assert len(ret)-1 == a+b+c+d+2
        count['paired returns'] += 1

# Project exterior vertices to other cell labels. Erase closed subwalks
# while keeping original crossing edges by index even in the digon case.
for n in range(1,9):
    for walk in product(range(4),repeat=n):
        path = []
        for i,v in enumerate(walk):
            if v in path:
                path = path[:path.index(v)+1]
            else:
                path.append(v)
        assert path[0]==walk[0] and path[-1]==walk[-1]
        assert len(set(path))==len(path)
        assert set(zip(path,path[1:])) <= set(zip(walk,walk[1:]))
        count['exterior walks'] += 1
        count['digons'] += int(len(path)==1)
for key in sorted(count):
    print(key,count[key])
