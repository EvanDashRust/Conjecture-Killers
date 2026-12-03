"""Necessary path menus for a clean narrow fork tree of height at most two.

The four leaves need not be equal.  Work with bit sets of physical lengths.
"""
from itertools import combinations_with_replacement as pairs, product
import argparse
import json
from fork_chart_ears import chart, dyadic, paths


def bits(values):
    result = 0
    for x in values:
        result |= 1 << x
    return result


def lengths(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def minimal(menus):
    keep = []
    for m in sorted(set(menus), key=lambda x:(x.bit_count(), x)):
        if not any(prev & m == prev for prev in keep):
            keep.append(m)
    return keep


def compatible(m, n):
    """Two disjoint child routes and the two available closing offsets."""
    return not any(dyadic(x+y+5) or dyadic(x+y+6)
                   for x in lengths(m) for y in lengths(n))


def primitive(d, b, with_ears):
    if b < 3*d-4:
        return []
    order = 5
    while (order-4)**4 <= (b-3)**5:
        order += 1
    order -= order % 2
    menus = []
    for x,y,z in product(range(d,b+1), repeat=3):
        long = x+y+z-4
        if x>z or long>b or any(dyadic(k) for k in (x+y-2,y+z-2,x+z)):
            continue
        fixed = bits((d,b,x,y,z,long))
        if not with_ears:
            menus.append(fixed)
            continue
        graph = chart((x-2,y-2,z-2))
        spare = [u for u in range(2,len(graph)) if len(graph[u])==2]
        ends = [{u:paths(graph,t,u) for u in spare} for t in (0,1)]
        options = {u:[] for u in spare}
        for i,u in enumerate(spare):
            for v in spare[i+1:]:
                cycles = {h for _,h in paths(graph,u,v)}
                joins = {k+l for a,c in ((u,v),(v,u))
                         for p,k in ends[0][a] for q,l in ends[1][c] if not p&q}
                for h in range(1,order-len(graph)+2):
                    if h==1 and v in graph[u] or any(dyadic(h+k) for k in cycles):
                        continue
                    add = {h+k for k in joins}
                    if min(add,default=d)<d or max(add,default=b)>b:
                        continue
                    option = fixed | bits(add)
                    options[u].append(option)
                    options[v].append(option)
        # Every spare site must have at least one ear. These menus may come from
        # incompatible ears; treating them independently only relaxes the test.
        keep = [fixed]
        for row in sorted(options.values(),key=len):
            keep = minimal(m | n for m in keep for n in minimal(row))
            if not keep:
                break
        menus.extend(keep)
    return minimal(menus)


def serial(d, b):
    delta = b-2*d
    x = max(0, (22*d-126-46*delta+30)//31)
    # A triangle or seven-site end exists because both larger end costs
    # would already exceed 2*delta+2.  Its one-step variation is independent
    # of the U variations in the middle on a chosen extreme path.
    required = {d+3*i+j for i in range(x+1) for j in (0,1)}
    required.update(range(b-x-1,b+1))
    if b < 18:
        # A large end supplies >=15 at either exit, plus a seam and
        # an independently chosen path of length >=2 in the other end.
        # With delta<=4 the fifteen-site end costs at least twelve,
        # so both ends are triangles or seven-site poles.
        required.update((d+2, b-2))
    if d >= 14:
        # Budget ten forces +4 by the triangle/large-end calculation.
        # The inequality for no-U, two-triangle chains is 2d<=27.
        required.add(d+4)
    return bits(required)


def run(d, use_ears):
    leaves = []
    for delta in (3,4):
        b = 2*d+delta
        if b<17 or 41*delta<15*d-117:
            continue
        leaves.append(serial(d,b))
        leaves.extend(primitive(d,b,use_ears))
    leaves = minimal(leaves)
    forks = {}
    for a,b in pairs(leaves,2):
        if compatible(a,b):
            u = a|b
            forks[(u<<3)|(u<<4)] = a,b
    count = 0
    distinct = 0
    examples = []
    for p,q in pairs(minimal(forks),2):
        if not compatible(p,q):
            continue
        count += 1
        all_leaves = (*forks[p], *forks[q])
        if len(set(all_leaves))>1:
            distinct += 1
            if len(examples)<2:
                examples.append([list(lengths(m)) for m in all_leaves])
    return dict(distance=d,leaf_menus=len(leaves),child_menus=len(minimal(forks)),
                surviving_pairs=count,unequal=distinct,examples=examples)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--ears",action="store_true")
    args = p.parse_args()
    for d in range(7,19):
        print(json.dumps(run(d,args.ears)),flush=True)
