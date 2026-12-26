"""A local tight control and the one unused nonzero label."""
from collections import Counter
from itertools import combinations
from check_five_profiles import A0, code_ok, cycles_ok, paths, ports

def main():
    h=A0+((0,9,12),(0,3,13),(5,8,14))
    assert code_ok(h) and cycles_ok(h)
    g=[set() for _ in range(20)]
    for i,c in enumerate(h):
        for r in c:
            if r<10:
                g[i].add(10+r);g[10+r].add(i)
    assert all(len(z) in (2,3) for z in g)
    assert [sum(len(z)==2 for z in part) for part in (g[:10],g[10:])]==[5,5]
    assert all(sum(r in c for c in h)==1 for r in range(10,15))
    span={0:()}
    for x,c in enumerate(h):
        m=sum(1<<r for r in c)
        span.update({z^m:s+(x,) for z,s in span.items()})
    assert len(span)==1024
    rows=[min((1<<r)^z for z in span) for r in range(15)]
    images=[t for t in range(1<<15) if all((t^z)>=t for z in span)]
    assert len(images)==32 and len(set(rows))==15
    extra=[x for x in images if x and x not in rows and
           not any((x^a^b) in span for a,b in combinations(rows,2))]
    assert len(extra)==1
    tri=[s for z,s in span.items() if z.bit_count()==3]
    counts=Counter(map(len,tri))
    assert counts=={1:10,3:5,7:5}
    hexagons=[set(t) for t in tri if len(t)==3]
    sevens=[set(t) for t in tri if len(t)==7]
    assert all(sum(t<s for t in hexagons)==2 for s in sevens)
    assert all(sum(t<s for s in sevens)==2 for t in hexagons)
    checks=0
    for x,y in combinations(ports(g),2):
        s={k-1 for k in paths(g,x,y)}
        for d in range(1,7):
            if d%2==min(s)%2:
                assert any(k+d in (4,8,16,32) for k in s)
                checks+=1
    print('real parts 10 10, bivalents 5 5, dyadic-free')
    print('representatives by size',sorted(counts.items()))
    print('labels',*rows,'uncovered nonzero label',*extra)
    print('external return tests through length six',checks)
    print('PASS. A local control only.')

if __name__=='__main__':
    assert __debug__
    main()
