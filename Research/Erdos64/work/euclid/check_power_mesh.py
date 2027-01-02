"""Finite checks of the adaptive cuts and the small-cap splice in PowerMesh.

Tests for abstract cells retain all assigned contacts and star coordinates.
The star-free input in these models always has a small cover. This script
does not derive that input or the net property from the distance hypothesis.
"""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

q = 2
s = 500
L = 250*s
rng = Random(649295)
info = Counter()


def trial(points, end, star):
    # x forward, y backward. The representative can have raised y.
    old = sorted(points)
    curve = [(a, max(y for x, y in old[:i+1])) for i, (a, b) in enumerate(old)]
    assert all(0 <= y-b <= 2*q for (a, b), (x, y) in zip(old, curve))
    marks = [[], []]
    coord = [(0, 0), end]
    freeze = [None, None]
    sign = 1
    index = list(range(len(old)))
    status = None
    width = 0
    steps = 0

    def put(axis, a, b):
        nonlocal width
        a, b = min(a, b), max(a, b)
        a, b = max(a, 0), min(b, end[axis])
        assert a <= b
        width += b-a
        marks[axis].append((a, b))

    def marked(axis, v):
        return any(l <= v <= h for l, h in marks[axis])

    def boundary(point):
        for axis in (0, 1):
            put(axis, point[axis]-100*q, point[axis]+100*q)

    def absolute(axis, dist):
        return start[axis] + sign*dist

    def local(pt, axis):
        return sign*(pt[axis]-start[axis])

    def portion(axis, a, b, length):
        lo = max(0, min(a, length))
        hi = max(lo, min(b, length))
        put(axis, absolute(axis, lo), absolute(axis, hi))

    def cannot_see(i):
        return marked(0, old[i][0]) or marked(1, old[i][1])

    boundary((0, 0))
    boundary(end)
    while True:
        assert steps <= (sum(end) // L) + 1
        side = int(sign < 0)
        start, far = coord[side], coord[side ^ 1]
        lengths = tuple(local(far, a) for a in (0, 1))
        if min(lengths) <= 10*L:
            a = int(lengths[1] < lengths[0])
            put(a, start[a], far[a])
            status = "short"
            break
        scan = index[::sign]
        first = next((i for i in scan if min(local(curve[i], a) for a in (0, 1)) >= 20*s), None)
        if first is None:
            for a in (0, 1):
                portion(a, 0, 21*s, lengths[a])
            status = "flat"
            break
        r = old[first]
        pos = curve[first]
        assert min(local(r, a) for a in (0, 1)) >= 20*s-2*q
        advanced = max(local(pos, a) for a in (0, 1)) >= L
        if not advanced:
            possible = [(a, v) for a in (0, 1) for v in star[a]
                        if local(r, a)+5*s <= sign*(v-start[a]) <= 2*L]
            if possible:
                a, v = possible[0]
                freeze[side] = (a, v, r)
                if side:
                    status = "settled"
                    break
                info["freeze_left"] += 1
                sign = -1
                continue
        steps += 1
        if advanced:
            nxt = pos
            through = scan.index(first)
            info["large"] += 1
        else:
            # Use linear interpolation in both orientations.
            prev, through = pos, scan.index(first)
            for j, pt in list(zip(scan, [curve[i] for i in scan]))[through+1:]+[(None, far)]:
                if max(local(pt, a) for a in (0, 1)) >= L:
                    times = [(L-local(prev, a))/(local(pt, a)-local(prev, a))
                             for a in (0, 1) if local(pt, a) > local(prev, a)]
                    w = min(times)
                    nxt = tuple(start[a]+sign*round(local(prev, a)+w*sign*(pt[a]-prev[a]))
                                for a in (0, 1))
                    break
                prev = pt
                through += 1
            assert max(local(nxt, a) for a in (0, 1)) == L
            info["star_free"] += 1
        boundary(nxt)
        for a in (0, 1):
            portion(a, 0, 21*s, local(nxt, a))
            if not advanced:
                portion(a, local(r, a)-10*s, local(r, a)+10*s, local(nxt, a))
        done = scan[:through+1]
        todo = [i for i in done if not cannot_see(i)]
        if advanced:
            assert not todo
        elif todo:
            # Check the complete star-free ranges. A supplied tiny cover
            # suffices here. The bound from TwoRails is checked as a cap.
            for a in (0, 1):
                lo = min(old[i][a] for i in todo)
                hi = max(old[i][a] for i in todo)
                assert not any(lo <= v <= hi for v in star[a])
                assert min(lo, hi) >= min(start[a], nxt[a])+90*q
                assert max(lo, hi) <= max(start[a], nxt[a])-90*q
            hits = 0
            for i in todo:
                if cannot_see(i):
                    continue
                a = i % 2
                val = old[i][a]
                put(a, val-40*q, val+40*q)
                hits += 1
            assert hits <= 11*q+7
            info["supplied_cover"] += hits
        assert all(cannot_see(i) for i in done)
        index = scan[through+1:][::sign]
        coord[side] = nxt
        if side:
            info["from_right"] += 1
            assert freeze[0] is not None
    info[status] += 1
    if status == "settled":
        targets = [[], []]
        for side, (a, v, r) in enumerate(freeze):
            sign = 1-2*side
            put(a, coord[side][a], r[a]+sign*100*q)
            targets[a].append(v)
            targets[1-a].append(r[1-a])
        for side, (a, v, r) in enumerate(freeze):
            assert marked(a, r[a]) and not marked(1-a, r[1-a])
            assert v in star[a] and not marked(a, v)
        for a in (0, 1):
            x, y = targets[a]
            assert y-x >= s
            assert all(r <= x-s or l >= y+s for l, r in marks[a])
            assert x-coord[0][a] <= 2*L and coord[1][a]-y <= 2*L
    else:
        assert all(cannot_see(i) for i in range(len(old)))
        if freeze[0]:
            info["discarded"] += 1
            a, v, r = freeze[0]
            if marked(a, v) or marked(1-a, r[1-a]):
                info["consumed"] += 1
    assert width <= 30*L+10**4*q*s*steps
    info["systems"] += 1


# Exhaustive motion words with deterministic star flags.
moves = [(0, 3*L), (3*L, 0), (L//6, L//6), (6*L, 6*L), (L//8, 3*L), (3*L, L//8)]
for word in product(moves, repeat=4):
    x = y = 0
    contact = []
    for dx, dy in word:
        x, y = x+dx, y+dy
        contact.append((x, y))
    end = (x+11*L, y+11*L)
    for front, back in product((0, 1, 2), repeat=2):
        stars = [[], []]
        if front < 2:
            stars[front].append(L)
        if back < 2:
            stars[back].append(end[back]-L)
        trial(contact+[(end[0]-L//4, end[1]-L//4)], end, stars)
for _ in range(2500):
    x = y = 0
    steps = []
    stars = [[], []]
    for j in range(rng.randrange(5, 26)):
        dx, dy = rng.choice(moves + [(1, 0), (0, 1)]*2)
        x += dx
        y += dy
        yy = max(0, y-rng.randint(0, 2*q))
        steps.append((x, yy))
        for axis, c in enumerate((x, y)):
            if rng.randrange(7) == 0:
                stars[axis].append(c+L//3)
    end = (x+rng.randrange(2*L), y+rng.randrange(2*L))
    trial(steps, end, [[s for s in lst if s < end[a]] for a, lst in enumerate(stars)])
# The left reservation is lost when a far-side cut leaves a very short axis.
trial([(L//4, L//4), (30*L, 30*L)], (32*L, 32*L), [[L], []])
for axis in (0, 1):
    flat = [(i*L, 5*s) if axis == 0 else (5*s, i*L) for i in range(1, 19)]
    trial(flat, (19*L, 19*L), [[], []])

# Two explicit splice mechanisms. Replace selected P blocks by shorter
# parallel links, each gaining one, or make the geodesic rail disjoint and
# use a real connector at the splice. T here caps projection distance only.
for fixed in (False, True):
    f = nx.path_graph(901)
    path = [0]
    site = 901
    for i in range(1, 91):
        stop = i*10 if (i == 90 or fixed) else site+8
        link = [path[-1]]+list(range(site, site+8))+[stop]
        nx.add_path(f, link)
        path.extend(link[1:])
        if not fixed and i < 90:
            f.add_edge(stop, i*10)
        site += 9
    assert nx.shortest_path_length(f, 0, 900) == len(path)-1
    for i in range(2, 90):
        before, after = path[:9*i+1], list(range(i*10, 901))
        meet = set(before).intersection(after)
        if meet:
            assert fixed
            w = max(meet)
            new = before[:before.index(w)] + after[after.index(w):]
        else:
            assert not fixed
            new = before+after
        assert nx.is_simple_path(f, new)
        assert 0 < 901-len(new) < 90
        info["splice"] += 1
for k in sorted(info):
    print(k, info[k])
assert all(info[k] for k in ("consumed", "star_free", "supplied_cover", "large",
                             "flat", "discarded", "settled", "from_right"))
