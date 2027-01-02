"""Finite controls for the neighborhood stop and physical matching charge.

The private substitutions here have prices two and three on explicit
paths. No local extraction hypothesis is needed for these checks.
"""
from itertools import product


def arms():
    checks = 0
    for R in range(4, 36):
        z = {('old',i) for i in range(3)}
        q = ('old-neighbor',0)
        for length in range(1,R+1):
            prior = [('P',0)] + [('first',j) for j in range(1,length)] + [q]
            for hit in range(1,length+1):
                for variant in (0,1):
                    fresh = [('P',1)] + [('second',j)
                             for j in range(1,R-1+variant)] + [prior[hit]]
                    new = fresh + prior[hit-1::-1]
                    assert len(new)==len(set(new))
                    assert new[0] == ('P',1) and new[-1]==('P',0)
                    assert all(v[0]!='P' for v in new[1:-1])
                    assert not z.intersection(new)
                    assert len(new)-1 == R-1+variant+hit <= 2*R
                    checks += 1
    return checks


def zigzags():
    count = 0
    # True increasing ear lists, with all old cuts at a single hit.
    for t in range(2,12):
        r = 2*t+1
        cut = 4*r+20
        n = 2*cut
        for forward in (0,1):
            a = [2*i+1 for i in range(r)]
            b = [cut+4+3*i for i in range(r)]
            p = list(range(a[0]+1))
            for i in range(r):
                x,y = (a[i],b[i]) if i%2==0 else (b[i],a[i])
                assert p[-1]==x
                p.extend([('link',i),y])
                nxt = n if i==r-1 else b[i+1] if i%2==0 else a[i+1]
                p.extend(range(y+1,nxt+1))
            if not forward:
                p.reverse()
            assert len(p)==len(set(p))
            assert len(p)-1+r <= n+3*r
            count += 1
    return count

def rank():
    checks = cases = 0
    for t in (2,3,5):
        l = 2*t+7
        n = 6*l+8
        ears = [(3*i+2,n-3*i-2) for i in range(l)]
        r = [sum(a<x<b for a,b in ears) for x in range(n+1)]
        for x,y in product(range(n+1),repeat=2):
            if x>=y:
                continue
            if r[x]>r[y]:
                x,y = n-y,n-x
            diff = r[y]-r[x]
            eligible = [(a,b) for a,b in ears if x<a<y<b]
            assert len(eligible)>=diff-1
            checks += 1
            for h in range(1,4):
                if diff<=2*t+h:
                    continue
                chosen = eligible[h-1:][::-1][:2*t]
                assert len(chosen) == 2*t
                path = list(range(x+1))
                path.extend(('aux',v) for v in range(h-1))
                path.append(y)
                for i,(a,b) in enumerate(chosen):
                    if i%2==0:
                        assert b>path[-1]
                        path.extend(range(path[-1]+1,b+1))
                        path.extend([('mark',i),a])
                    else:
                        assert path[-1]>a
                        path.extend(range(path[-1]-1,a-1,-1))
                        path.extend([('mark',i),b])
                path.extend(range(path[-1]+1,n+1))
                assert len(path)==len(set(path))
                assert len(path)-1+2*t<=n+h+3*2*t
                cases += 1
    return checks,cases


if __name__=="__main__":
    print("two arrivals avoiding old set",arms())
    print("increasing zigzags",zigzags())
    print("rank comparisons and nested lifts",rank())
