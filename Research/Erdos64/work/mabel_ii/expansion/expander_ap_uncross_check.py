"""Small ordered-match tests for the simultaneous reversal theorem."""
from itertools import combinations, permutations
from random import Random


def crosses(e,f):
    a,c = e
    b,d = f
    return a < b < c < d or b < a < d < c


def matchings(points):
    if not points:
        yield []
        return
    x = points[0]
    for j in range(1,len(points)):
        y = points[j]
        for rest in matchings(points[1:j]+points[j+1:]):
            yield [(x,y)] + rest


def reversal(edges, size, width):
    cross = [(a,b,c,d) for (a,c),(b,d) in combinations(sorted(edges),2)
             if a < b < c < d]
    all_tips = [x for pair in cross for x in pair]
    assert len(set(all_tips)) == len(all_tips)
    for a,b,c,d in cross:
        assert b-a<width and d-c<width
    path = list(range(size))
    touched = set()
    for (a,b,c,d) in sorted(cross, key=lambda row:row[-1]-row[0]):
        i,j,k,l = [path.index(v) for v in (a,b,c,d)]
        assert i<j<k<l
        A, B = (a,c), (b,d)
        path = path[:i+1]+[A]+path[j:k+1][::-1]+[B]+path[l:]
        assert len(path)==len(set(path))
        touched.update((A,B))
        assert touched<=set(path)
        for x,y in touched:
            t = path.index((x,y))
            assert {path[t-1],path[t+1]}=={x,y}
    return len(cross)


def systems():
    checked = switches = 0
    for n in range(2,6):
        for match in matchings(list(range(2*n))):
            deg = [sum(crosses(edge, f) for f in match) for edge in match]
            if max(deg)>1 or any(
                    (b-a>1 or d-c>1) for (a,c),(b,d) in combinations(match,2)
                    if a<b<c<d):
                continue
            switches += reversal(match,2*n,2*n)
            checked += 1
    return checked,switches


def bins():
    rng = Random(639487)
    checked = touched = 0
    for _ in range(2000):
        width = rng.randint(3,9)
        size = width*rng.randint(2,10)
        available = list(range(size))
        rng.shuffle(available)
        slots = [(min(a,b),max(a,b)) for a,b in
                 zip(available[::2],available[1::2]) if abs(a-b)>width]
        good = []
        for a,b in slots:
            trial = good+[(a,b)]
            def unique(x,y):
                F = [c//width for c,d in trial if x<c<y<d]
                B = [d//width for c,d in trial if c<x<d<y]
                return len(set(F))==len(F) and len(set(B))==len(B)
            if all(unique(x,y) for x,y in trial):
                good = trial
        groups = {}
        for a,b in good:
            groups.setdefault((a//width,b//width),[]).append((a,b))
        retained = []
        for group in groups.values():
            drop = {min(group),max(group),min(group,key=lambda e:e[1]),
                    max(group,key=lambda e:e[1])}
            retained.extend(set(group)-drop)
        for (a,c),(b,d) in combinations(sorted(retained),2):
            if a<b<c<d:
                assert a//width == b//width and c//width == d//width
        touched += reversal(retained,size,width)
        checked += 1
    return checked,touched


def repeated():
    tested = switches = 0
    for h in range(4,9):
        for order in permutations(range(h)):
            if any(sum(order[j]>v for j in range(i+1,h))>1 or
                   sum(order[j]<v for j in range(i))>1 for i,v in enumerate(order)):
                continue
            spans = [(i,3*h+order[i]) for i in range(1,h-1)
                     if 0<order[i]<h-1]
            switches += reversal(spans,4*h,h)
            tested += 1
    return tested,switches


if __name__ == '__main__':
    print('ordered short systems, doublets', *systems())
    print('cross-bin tests, doublets', *bins())
    print('repeated bin pairs, doublets', *repeated())
