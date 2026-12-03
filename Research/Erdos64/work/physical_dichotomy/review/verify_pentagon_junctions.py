"""Independently reconstruct junction geometries, cycle space, cuts and free-port optima."""
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
import json

from verify_pentagon_tables import RINGS, automorphisms, masks_for


def check_orbits(rows):
    adjacent = [{3,4},{5,6}]
    opposite = [{3,6},{4,5}]
    def kind(k, ends):
        a,b = sorted(ends)
        if k == "P":
            return "near" if b-a in (1,4) else "far"
        return "near" if {a,b} in adjacent else "far" if {a,b} in opposite else "-"
    def allowed(mid, leaf, ab, xy):
        pair = kind(mid,xy), kind(leaf,ab)
        if mid == leaf == "P":
            return pair == ("far","far")
        if mid == leaf == "H":
            return set(pair) == {"near","far"}
        return pair == (("near","far") if mid == "P" else ("far","near"))
    def shape(mid, leaf1, A, leaf2, B):
        return mid, tuple(sorted(((leaf1,tuple(sorted(A))), (leaf2,tuple(sorted(B))))))

    universe = set()
    for mid in RINGS:
        sides = [(leaf, tuple(zip(ab,xy)), set(xy)) for leaf in RINGS
                 for ab in combinations(RINGS[leaf][2],2)
                 for xy in permutations(RINGS[mid][2],2) if allowed(mid,leaf,ab,xy)]
        for (l,A,x),(r,B,y) in combinations(sides,2):
            if x.isdisjoint(y):
                universe.add(shape(mid,l,A,r,B))
    covered = set()
    for row in rows:
        mid, l, r = row["center"], row["left"], row["right"]
        orbit = {shape(mid,l,[(s[i],p[j]) for i,j in row["L"]],
                       r,[(t[i],p[j]) for i,j in row["R"]])
                 for p,s,t in product(*map(automorphisms,(mid,l,r)))}
        assert covered.isdisjoint(orbit)
        covered.update(orbit)
    assert covered == universe
    return len(universe)


def cycle_masks(n, es, stars):
    # Fundamental cycles relative to an arbitrary spanning tree.
    rootpath = {0:0}
    tree = set()
    while len(rootpath) < n:
        for i,(v,w) in enumerate(es):
            if (v in rootpath) != (w in rootpath):
                if v not in rootpath:
                    v,w = w,v
                rootpath[w] = rootpath[v] ^ (1<<i)
                tree.add(i)
    space = [0]
    for i,(v,w) in enumerate(es):
        if i not in tree:
            fundamental = rootpath[v] ^ rootpath[w] ^ (1<<i)
            space += [z^fundamental for z in space]
    ans = []
    for z in space:
        if z.bit_count() not in (4,8,16):
            continue
        # At maximum degree three a connected nonempty even edge set is a circle.
        reached = z & -z
        while True:
            new = reached
            for star in stars:
                if star & reached:
                    new |= star & z
            if new == reached:
                break
            reached = new
        if reached == z:
            ans.append(z)
    return ans


def optimum_table(n, stars, ports):
    # Full enumeration of cuts, fixing vertex 0's color; order by Gray code.
    best = {}
    crossing = 0
    for index in range(1 << (n-1)):
        if index:
            crossing ^= stars[(index & -index).bit_length()]
        sig = ((index ^ (index >> 1)) << 1) & ports
        best[sig] = max(best.get(sig,0),crossing.bit_count())
    return best


@cache
def colors(mid, leaf, remapped):
    return masks_for(mid,leaf,remapped)[1]


def check_row(row):
    mid,l,r = row["center"], row["left"], row["right"]
    n0,n1,n2 = (RINGS[k][0] for k in (mid,l,r))
    n = n0+n1+n2
    A,B = [tuple((j,i) for i,j in row[part]) for part in ("L","R")]
    cmask = (1<<n0)-1
    assignments = {x | ((y>>n0)<<(n0+n1)) for x,y in product(colors(mid,l,A),colors(mid,r,B))
                   if (x & cmask) == (y & cmask)}
    assert len(assignments) == row["compatible"]
    es = [(v+offset,w+offset) for k,offset in [(mid,0),(l,n0),(r,n0+n1)]
          for v,w in RINGS[k][1]]
    es += [(v,w+offset) for joins,offset in [(A,n0),(B,n0+n1)] for v,w in joins]
    stars = [sum(1<<i for i,e in enumerate(es) if v in e) for v in range(n)]
    ports = sum(1<<v for v,star in enumerate(stars) if star.bit_count()==2)
    assert ports.bit_count() == 7
    cycles = cycle_masks(n,es,stars)
    good = {}
    for c in assignments:
        matches = sum(1<<i for i,(v,w) in enumerate(es) if (((c>>v)^(c>>w)) & 1) == 0)
        assert all((star & matches).bit_count() <= 1 for star in stars)
        if all((z & matches).bit_count() > 2 for z in cycles):
            good[c] = len(es)-matches.bit_count()
    assert len(good) == row["local_avoid"]
    best = optimum_table(n,stars,ports) if good else {}
    survivors = set()
    for c,score in good.items():
        for sig,maxscore in best.items():
            flips = (sig ^ (c & ports)).bit_count()
            if maxscore-score > min(flips, ports.bit_count()-flips):
                break
        else:
            survivors.add(c)
    assert survivors == set(row["extendible_colors"])
    return len(assignments), len(good), len(survivors)


if __name__ == "__main__":
    rows = json.loads((Path(__file__).resolve().parents[1] / "pentagon_junctions.json").read_text())
    assert len(rows) == 7
    print("Labeled geometries covered up to interchange of the two neighbors:",check_orbits(rows))
    totals = [0,0,0]
    for row in rows:
        counts = check_row(row)
        print(row["center"],row["left"],row["right"],row["L"],row["R"],counts)
        totals = [a+b for a,b in zip(totals,counts)]
    print("Total compatible, locally avoiding, and extendible:",totals)
