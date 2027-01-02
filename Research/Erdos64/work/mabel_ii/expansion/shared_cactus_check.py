"""Finite cactus calculation for shared_geodesic_cactus.md.

python -B shared_cactus_check.py
python -B shared_cactus_check.py --dual  # also check masks and cycles by DFS

Ordinary vertices are tuples of physical addresses. An integer is an actual
coordinate on the shortest path. Returned states include potential bounds
from the entire branch even when its direct-contact chain was truncated.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
import sys


POWERS = (4, 8, 16)
W = 64                         # signed displacement d uses bit W+d
DUAL = "--dual" in sys.argv


def kind(t):
    if isinstance(t, int):
        return "I"              # direct incidence
    if isinstance(t[0], str):
        return t[0]             # R triangle, B bridge leading to triangle
    return "L"                  # bridge leading to two branches or cutoff


def ring(t, u):
    return ("R",) + tuple(sorted((t,u), key=repr))


@lru_cache(None)
def shift(t, r):
    k = kind(t)
    if k == "I":
        return t + r
    if k == "R":
        return ring(shift(t[1], r), shift(t[2], r))
    if k == "B":
        return ("B", shift(t[1], r))
    return tuple(sorted((shift(v, r) for v in t), key=repr))


@lru_cache(None)
def reach(t):
    """Real pairs (Q coordinate, length) accessible from this root."""
    k = kind(t)
    if k == "I":
        return ((t,1),)
    if k == "R":
        return tuple(sorted({(x,h+g) for v in t[1:]
                             for x,h in reach(v) for g in (1,2)}))
    parts = t if k == "L" else t[1:]
    return tuple(sorted({(x,h+1) for v in parts for x,h in reach(v)}))


def truncate(t, remaining=6):
    if kind(t) != "L" or len(t) != 2:
        return t
    direct = [x for x in t if isinstance(x,int)]
    if len(direct) != 1:
        return t
    if remaining == 1:
        return (direct[0],)
    u = next(v for v in t if isinstance(v,tuple))
    return direct[0], truncate(u,remaining-1)


def canonical(t, a, b):
    first = min(x for x,k in reach(t))
    return shift(t,-first), a-first, b-first


@lru_cache(None)
def forbidden_targets(t, s):
    mask = 0
    for x,h in reach(t):
        for p in POWERS:
            d = p - h - s
            if d >= 0:
                mask |= (1 << (W+x-d)) | (1 << (W+x+d))
    return mask


def offsets(mask):
    while mask:
        yield (mask & -mask).bit_length() - 1 - W
        mask &= mask - 1


def allowed(A, h, B):
    """Offsets of B allowed by the h-step connector to A."""
    t,a,b = A
    u,c,d = B
    lo, hi = a-d-h, b-c+h
    assert lo >= -W
    mask = ((1 << (hi-lo+1)) - 1) << (lo+W)
    for x,k in reach(u):
        mask &= ~(forbidden_targets(t,k+h) >> x)
        if not mask:
            break
    if h == 0 and t == u == 0:
        mask &= ~(1 << W)  # two coincident direct edges are impossible
    if DUAL:
        literal = {j for j in range(lo,hi+1)
                   if not (h == 0 and t == u == j == 0)
                   and all(abs(x-y-j)+i+k+h not in POWERS
                           for x,i in reach(t) for y,k in reach(u))}
        assert literal == set(offsets(mask))
    return mask


def graph(row, joint=False, wrap=False):
    """Restore exact incidences and Q. A wrap adds one bare gate."""
    G = defaultdict(set)

    def edge(a, b):
        assert a != b and b not in G[a]
        G[a].add(b)
        G[b].add(a)

    def add(t, base, j):
        k = kind(t)
        if k == "I":
            edge(base,t)
            return
        q = base + (j,)
        if k == "R":
            a,b = q+(0,), q+(1,)
            edge(base,a)
            edge(base,b)
            edge(a,b)
            add(t[1],a,0)
            add(t[2],b,0)
        else:
            edge(base,q)
            for p,u in enumerate(t if k == "L" else t[1:]):
                add(u,q,p)

    for i,t in enumerate(row):
        if joint:
            add(t,(0,),i)
        else:
            add(t,(i,),0)
            if i:
                edge((i-1,),(i,))
    if wrap:
        edge((-1,),(0,))
        edge((-1,),(len(row)-1,))
    labels = sorted(x for x in G if isinstance(x,int))
    for x in range(labels[0],labels[-1]):
        edge(x,x+1)
    return G, labels


def halves(G, labels):
    """Join equal-length half paths only when their interiors are disjoint."""
    index = {v:i for i,v in enumerate(G)}
    adj = [tuple(index[u] for u in G[v]) for v in G]
    used = 0
    for start in labels:
        v = index[start]
        used |= 1 << v
        layer = [(v,0)]
        for i in range(1,9):
            layer = [(w,p | (1<<w)) for x,p in layer for w in adj[x]
                     if not ((p | used) >> w) & 1]
            if not layer:
                break
            if i in (2,4,8):
                at = {}
                for w,p in layer:
                    interior = p ^ (1<<w)
                    masks = at.setdefault(w,[])
                    if any(not interior & q for q in masks):
                        return True
                    masks.append(interior)
    return False


def exhaustive(G):
    """Check all starting sites by a separate direct simple-cycle search."""
    retired = set()
    for a in G:
        path = {a}

        def dfs(x):
            if len(path) in POWERS and a in G[x]:
                return True
            if len(path) == max(POWERS):
                return False
            for v in G[x]:
                if v in path or v in retired:
                    continue
                path.add(v)
                if dfs(v):
                    return True
                path.remove(v)
            return False

        if dfs(a):
            return True
        retired.add(a)
    return False


def forbidden(row, joint=False, wrap=False):
    if wrap and len(row)+1 in POWERS:
        return True
    G, labels = graph(row, joint, wrap)
    result = halves(G, labels)
    if DUAL:
        assert result == exhaustive(G)
    return result


def transitions(A, B, stats):
    t,a,b = A
    u,c,d = B
    if kind(t) != "R" and kind(u) != "R":
        for j in offsets(allowed(A,0,B)):
            v = shift(u,j)
            stats["pair"] += 1
            if not forbidden((t,v),joint=True):
                yield canonical(truncate((t,v)), max(a,c+j)-1, min(b,d+j)+1)
    for j in offsets(allowed(A,1,B) & allowed(A,2,B)):
        triangle = ring(t, shift(u,j))
        stats["ring"] += 1
        if not forbidden((triangle,),joint=True):
            yield canonical(triangle, max(a,c+j)-1, min(b,d+j)+1)


def build():
    fresh = {(0,-1,1)}
    old = set()
    stats = defaultdict(int)
    layers = []
    while fresh:
        new = set()
        layers.append(len(fresh))
        for t,a,b in fresh:
            if kind(t) == "R":
                new.add((("B",t),a-1,b+1))
            assert all(x-h <= a <= b <= x+h for x,h in reach(t))
            for j in range(-b,2-a):
                if t == 0 and j in (0,1):
                    continue
                stats["leaf"] += 1
                assert forbidden((0,1,shift(t,j)),joint=True)
            for x in (2,3):
                q = ring(0,x)
                for j in range(x-2-b,3-a):
                    stats["cap"] += 1
                    assert forbidden((q,shift(t,j)),joint=True)
        for A,B in combinations_with_replacement(sorted(old|fresh,key=repr),2):
            if A in old and B in old:
                continue
            new.update(transitions(A,B,stats))
        old |= fresh
        fresh = new-old
    assert len(old) == 540
    print("States", len(old), "new counts", layers)
    print("Retained graph tests", sorted(stats.items()))
    return sorted(old,key=repr)


def strip(S):
    """Test a contiguous sequence of attached units and one bare gate."""
    def normalized(word):
        return tuple((i,x-word[0][1]) for i,x in word)

    def arms(word):
        return [shift(S[i][0],s) for i,s in word]

    def closes(word):
        n = len(word)
        if n+1 in POWERS:
            return False
        for i,(a,x) in enumerate(word):
            for j,(b,y) in enumerate(word[:i]):
                other = n+1-i+j
                if not allowed(S[b],other,S[a]) & (1 << (W+x-y)):
                    return False
        return not forbidden(arms(word),wrap=True)

    m = len(S)
    adj = {i:set() for i in range(m)}
    for i in range(m):
        for j in range(i,m):
            for d in offsets(allowed(S[i],1,S[j])):
                if forbidden((S[i][0],shift(S[j][0],d))):
                    continue
                adj[i].add((j,d))
                adj[j].add((i,-d))
    words = {((i,0),(j,t)) for i in adj for j,t in adj[i]}
    counts = [len(words)]
    for n in range(3,27):
        longer = set()
        for h in words:
            i,b = h[-1]
            for j,r in adj[i]:
                q = h + ((j,b+r),)
                if normalized(q[1:]) not in words:
                    continue
                if not allowed(S[h[0][0]],n-1,S[j]) & (1 << (W+b+r)):
                    continue
                if n <= 6 and forbidden(arms(q)):
                    continue
                longer.add(q)
        words = longer
        counts.append(len(words))
        if n == 6:
            assert all(S[h[i][0]][0] == 0 for h in words for i in (2,3))
        assert not any(closes(h) for h in words)
    assert counts[:5] == [1305,674,580,384,314]
    print("Rail words for lengths 2 to 26", counts)
    print("All six-position centers direct, no one-gate cycles of orders 4 to 27")


if __name__ == "__main__":
    strip(build())
