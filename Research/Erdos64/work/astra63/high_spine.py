"""Upper-length reduction for the two apex neighbors. See apex_width_four.md."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

from check_apex_width_three import (adjacency, chains, forbidden_cycle, lengths,
                                    realize, required, trace)


def allowed(edges, m):
    if forbidden_cycle(edges):
        return False
    options = lengths(edges, 0, m)
    return min(options) >= m - 4 and max(options) <= m


def tripods():
    for word in chains(2):
        links, joints = realize(word)
        a, b = joints[0], joints[-1]
        if b in adjacency(links)[a]:
            continue
        menu = lengths(links, a, b)
        need = required(links, {a, b})
        for span in range(max(menu)+2, min(menu)+5):
            for r in range(3, span-2):
                label = {i: i+span for i in adjacency(links)}
                label[a], label[b] = 0, span
                edges = trace(span) + [(label[u], label[v]) for u, v in links]
                groups = [need] if need else [[i] for i in label if i not in (a,b)]
                for group in groups:
                    test = edges + [(label[i], r) for i in group]
                    if allowed(test, span):
                        yield word, span, r, tuple(group)


types = [(4,0), (5,0), (6,3), (7,3), (7,4)]


def physical(m, placements):
    edges = trace(m)
    n = m
    for i, g, r in placements:
        if r:
            edges.extend([(i,n+1), (n+1,i+r), (n+1,n+2), (n+2,i+r), (n+2,i+g)])
            n += 2
        else:
            edges.append((i,i+g))
    return edges


def positions(placements):
    return {v for i, g, r in placements for v in (i, i+g, i+r)}


def regular(placed=()):
    # Enumerate long placements with first start at 0, then add short chords
    # intersecting the first long interval in at least one edge.
    if placed:
        span = max(i+g for i,g,r in placed)
        g, r = placed[0][1:]
        shifted = tuple((i+1,u,v) for i,u,v in placed)
        for size in range(5):
            for starts in combinations(range(g+1),size):
                trial = shifted + tuple((i,2,0) for i in starts)
                n = max(i+u for i,u,v in trial)
                if allowed(physical(n,trial),n):
                    yield trial, int(g in (4,6) and size<4)
    first = placed[-1][0] if placed else 0
    stop = min((i+g for i,g,r in placed), default=1)
    for i in range(first, stop):
        for g,r in types:
            e = (i,g,r)
            if placed and e <= placed[-1]:
                continue
            trial = placed + (e,)
            m = max(s+u for s,u,v in trial)
            if allowed(physical(m,trial),m):
                yield from regular(trial)


def skeletons(m, catalog):
    # Only short chords.
    for k in range(5):
        if 2*k+8 < m+1:
            continue
        for starts in combinations(range(m-1),k):
            if any(i+1==j for i,j in zip(starts,starts[1:])):
                continue
            yield tuple((i,2,0) for i in starts)

    # The first long piece used by regular has shifted start 1.
    for cells, extra in catalog:
        if len(positions(cells))+2*extra+8 < m+1:
            continue
        for offset in range(-min(i for i,u,v in cells),
                            m+1-max(i+u for i,u,v in cells)):
            trial = tuple((i+offset,u,v) for i,u,v in cells)
            yield trial
            if extra:
                s, end = trial[0][0], sum(trial[0][:2])
                for k in range(m-1):
                    if k+2 <= s or k >= end:
                        yield trial + ((k,2,0),)


def leg(gap):
    return [i for i in range(max(2,gap-4),gap+1)
            if gap+i not in (4,8)]


def placed_tree(edges, feet, sizes):
    out = list(edges)
    n = max(adjacency(edges))
    if len(feet)==2:
        center = feet[0]
        feet = feet[1:]
    else:
        n += 1
        center = n
    for foot,size in zip(feet,sizes):
        path = [center] + list(range(n+1,n+size)) + [foot]
        out.extend(zip(path,path[1:]))
        n += size-1
    return out


def fill(edges, m, group):
    if len(group)<2:
        yield edges
    elif len(group)==2:
        for h in leg(group[1]-group[0]):
            test = placed_tree(edges,group,(h,))
            if allowed(test,m):
                yield test
    else:
        x,y,z = group[:3]
        for u,v,w in product(leg(y-x),leg(z-x),leg(z-y)):
            if (u+v-w)%2:
                continue
            a = (u+v-w)//2
            b,c = u-a,v-a
            if min(a,b,c)<1:
                continue
            test = placed_tree(edges,(x,y,z),(a,b,c))
            if allowed(test,m):
                yield test


def verify(m,catalog):
    before = after = 0
    for parts in skeletons(m,catalog):
        missing = sorted(set(range(m+1))-positions(parts))
        if len(missing)>8 or any(missing[i+2]-v < 3 for i,v in enumerate(missing[:-2])):
            continue
        actual = physical(m,parts)
        if not allowed(actual,m):
            continue
        before += 1
        for h in range(5):
            if len(missing)-h>4:
                continue
            for A in combinations(missing,h):
                if missing and missing[0] not in A:
                    continue
                B = sorted(set(missing)-set(A))
                if any(y-x<3 for f in (A,B) for x,y in zip(f,f[1:])):
                    continue
                for test in fill(actual,m,A):
                    for final in fill(test,m,B):
                        after += 1
    print(m,before,after)
    assert after==0


if __name__=='__main__':
    assert __debug__
    rows = sorted(tripods())
    print('tripods', rows)
    assert rows == [('---',6,3,(1,2)), ('---',7,3,(1,2)), ('---',7,4,(1,2))]
    catalog = list(regular())
    print('regular',len(catalog))
    print('m skeletons surviving')
    for m in range(11,30):
        verify(m,catalog)
