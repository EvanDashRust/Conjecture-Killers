"""Finite controls for retained_turn.md. No graph or numerical libraries."""
from collections import Counter
from itertools import combinations, permutations, product

assert __debug__


def validate(n, walk, free, contacts, lower, stats):
    # walk entries alternate closed path intervals and a source-label jump.
    assert len(walk) % 2 == 0 and walk[0] == 0 and walk[-1] == n
    intervals = [sorted(p) for p in zip(walk[::2], walk[1::2])]
    positions = sorted(intervals)
    assert all(b < c for (_, b), (c, _) in zip(positions, positions[1:]))
    assert sum(b-a for a,b in positions) >= lower
    jumps = list(zip(walk[1:-1:2], walk[2:-1:2]))
    arms = []
    for a,b in jumps:
        start, label = (a,b) if a in contacts else (b,a)
        assert start in contacts and label in contacts[start]
        arms.append((start,label))
    assert len({a for a,y in arms}) == len(arms)
    assert set(free) <= {a for a,y in arms}
    assert len({y for a,y in arms if a in free}) == 2

    # Compressed physical check. Every jump uses a triangle with entry at
    # its start and exits at two other sites. Both free triangles may visit
    # their unused third sockets. A separate private access only adds vertices.
    for bits in product((0,1),repeat=2):
        outcome = []
        choice = dict(zip(free,bits))
        for (l,r), (start,label) in zip(jumps,arms):
            outcome.extend([l])
            slot = contacts[start].index(label)
            options = [(start,slot)]
            if choice.get(start):
                options.insert(0,(start,1-slot))
            if l != start:
                options.reverse()
            outcome.extend(options+[r])
        assert len(outcome) == len(set(outcome))
        stats['two independent triangle choices'] += 1
    stats['tested arrangements'] += 1


def direct(stats):
    n = 34
    for a,b in combinations(range(7,28),2):
        for y,z in combinations([v for v in range(n+1) if v not in (a,b)],2):
            contacts = {a:(y,z), b:(y,z)}
            if z < a:
                w = [0,y,a,z,b,n]
            elif b < y:
                w = [0,a,y,b,z,n]
            else:
                i,j = sorted((a,y))
                l,r = sorted((b,z))
                w = [0,i,j,l,r,n]
            if sum(abs(i-j) for i,j in zip(w[::2],w[1::2])) < 2:
                assert y<a<b<z and y<2 and b-a<2 and n-z<2
                stats['deferred to separated groups'] += 1
                continue
            validate(n,w,(a,b),contacts,2,stats)


def grouped(stats):
    n = 200
    for tag in permutations(list(product((0,3,6),(194,197,200))),5):
        # One geometry test for either preferred orientation
        # suffices since the selected turns use opposite labels.
        rows = [(41+22*i,42+22*i,y,z) for i,(y,z) in enumerate(tag)]
        # Three values in this reduced layout do not ensure a monotone
        # triple. Test all monotone triples that are present.
        for mirror in (False,True):
            if mirror:
                rows = [(n-b,n-a,n-z,n-y) for a,b,y,z in reversed(rows)]
            contacts = {x:(y,z) for a,b,y,z in rows for x in (a,b)}
            for (p,_,_,u),(a,b,y,v),(q,_,_,w) in combinations(rows,3):
                if u<v<w:
                    route = [0,y,a,p,u,v,b,q,w,n]
                    stats['increasing'] += 1
                elif w<v<u:
                    route = [0,y,b,q,w,v,a,p,u,n]
                    stats['decreasing'] += 1
                else:
                    continue
                stats['reflected'] += mirror
                validate(n,route,(a,b),contacts,7,stats)
    for p in permutations(range(5)):
        assert any(i<j<k or k<j<i for i,j,k in combinations(p,3))


if __name__ == '__main__':
    counts = Counter()
    direct(counts)
    grouped(counts)
    for k,v in sorted(counts.items()):
        print(k, v)
