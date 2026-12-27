"""Independent finite checks for paired_two_label_count.md.

Enumerate the two-tail and four-arm routings by connected components,
rejecting detached cycles.  Then exercise the signing and sorting rules on
overlapping label pairs including repeated labels and displaced buckets.
"""
from collections import Counter
from itertools import permutations, product
from random import Random
from math import ceil

rng = Random(176429)


def route(x, t, p):
    """Delete alternating gaps on both rails and insert all rung edges."""
    assert len(set(t)) == len(t)
    edges = []
    for r, seq in enumerate([x, t]):
        idx = sorted(range(len(seq)), key=seq.__getitem__)
        for i in range(1, len(idx), 2):
            a, b = idx[i - 1], idx[i]
            assert seq[a] < seq[b]
        edges += [((r, -1), (r, idx[0]), seq[idx[0]])]
        for i in range(2, len(idx), 2):
            a, b = idx[i - 1], idx[i]
            edges += [((r, a), (r, b), seq[b] - seq[a])]
        edges += [((r, idx[-1]), (r, -2), 1000 - seq[idx[-1]])]
    edges.extend(((0, i), (1, i), v) for i, v in enumerate(p))
    adj = {}
    for a,b,w in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    assert all(len(a)==(1 if v[1]<0 else 2) for v,a in adj.items())
    seen = set()
    for r in (0, 1):
        cur = (r, -1)
        prev = None
        while True:
            if cur in seen:
                return None
            seen.add(cur)
            out = [v for v in adj[cur] if v != prev]
            if not out:
                if cur[1] != -2: return None
                break
            prev, cur = cur, out[0]
    if seen != set(adj):
        return None
    return sum(e[2] for e in edges) - 2000


def special_four():
    x = [10, 18, 26, 33]
    n = 0
    for t in permutations((2, 7, 42, 56)):
        if min(t[:2]) < max(t[2:]): continue
        for p in product((1, 5, 18), repeat=4):
            val = route(x,t,p)
            if t[0]>t[1] and t[2]>t[3]:
                assert val is None
                continue
            assert val is not None
            prev, later = (0,2), (1,3)
            for pair in (prev,later):
                sub = route(*([z[q] for q in pair] for z in (x,t,p)))
                assert sub is not None
                val -= sub
            assert val == 2*(x[2]-x[1]+min(t[:2])-max(t[2:]))
            n += 1
    return n


def checks(n,m):
    vals = sorted(rng.sample(range(10,990), n))
    records = [(i,*sorted(rng.sample(range(m),2))) for i in vals]
    stats = Counter()
    used = set()

    def node(rec, l, r):
        if not rec: return
        assert l < r
        assert all(l<=y<z<=r for x,y,z in rec)
        c = (l+r)//2
        cross = [(x,y,z) for x,y,z in rec if y<=c<z]
        seen = set()
        if len(cross)>2:
            idx = max((i for i,s in enumerate(cross)
                       if s[1] != cross[-1][1]), default=-1)
            for i,(x,y,z) in enumerate(cross[1:-1],1):
                if i==idx: continue
                h = min(cross[:i], key=lambda row:row[2])
                if i>idx:
                    assert y==cross[-1][1]
                    key = "y", 2*(x-y)
                elif h[2]>=z:
                    key = "z", 2*(x-z)
                else:
                    j,k = cross[idx],cross[-1]
                    assert h[0]<x<j[0]<k[0] and j[1]!=k[1] and h[2]<z
                    key = "4", 2*(j[0]-x+h[2]-max(j[1],k[1]))
                assert key not in seen
                seen.add(key)
                stats[key[0]] += 1
        rest = [u for u in rec if u not in cross]
        low = sum(z<=c for x,y,z in rest)
        hi = [u for u in rest[:low] if u[1]>c]
        lo = [u for u in rest[low:] if u[2]<=c]
        assert len(hi)==len(lo)
        if len(lo)>1:
            h,i = hi[:2]
            th = h[1]
            ti = i[2] if i[2]!=th else i[1]
            assert th!=ti
            exc = []
            keys = []
            for j,(x,y,z) in enumerate(lo):
                k = max((v[2] for v in lo[j+1:]),default=-1)
                if y>=k:
                    exc.append(z)
                else:
                    assert min(th,ti)>k>y
                    keys.append(2*(x-i[0]+min(th,ti)-k))
            assert all(a<b for a,b in zip(keys,keys[1:]))
            assert all(a>b for a,b in zip(exc,exc[1:]))
            stats["misplaced"] += len(keys)
        for a,_,_ in cross+hi+lo:
            assert a not in used
            used.add(a)
        node([u for u in rest[:low] if u[2]<=c],l,c)
        node([u for u in rest[low:] if u[1]>c],c+1,r)

    node(records,0,m-1)
    assert used == set(vals)
    return stats



def unequal_exit():
    for _ in range(5000):
        xh,x,xk = sorted(rng.sample(range(5,995),3))
        yk,y,z,zh = sorted(rng.sample(range(5,995),4))
        ell, c, e, f, ph, pk = (rng.randint(1,5000) for _ in range(6))
        for first in (0,1):
            pm,pp = ell+e+c*first, ell+f+c*(1-first)
            left = route((xh,x), (zh,y), (ph,pm))
            right = route((x,xk), (z,yk), (pp,pk))
            assert left is not None and right is not None
            uj = c+e+f-(z-y)
            const = pk-ph-xk-xh+yk+zh
            if first:
                assert right-left+uj == 2*(x-z+f)+const
            else:
                assert right-left-uj == 2*(x-y-e)+const


if __name__ == '__main__':
    print("compatible four-rung arithmetic trials",special_four())
    unequal_exit()
    print("unequal exit trials", 10000)
    stats = Counter()
    for n in (3, 5, 10, 40, 100, 200):
        for m in (2, 3, 5, 16, 33):
            for _ in range(25):
                stats.update(checks(n,m))
    print("sorting traversals",750,sorted(stats.items()))
