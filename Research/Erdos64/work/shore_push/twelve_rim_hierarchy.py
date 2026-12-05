"""Exact physical routing at a twelve-cycle joined to three four-port pieces."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from argparse import ArgumentParser


SINGLES = tuple(((i,j),) for i,j in combinations(range(4),2))
DOUBLES = (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2)))
STATES = SINGLES + DOUBLES
PORTS = tuple(tuple(sorted(i for edge in s for i in edge)) for s in STATES)
FULL = (1 << 9) - 1


def transform(w, shift, reverse):
    # The parent has label 0. Child interchange is also a symmetry.
    return tuple(w[(shift + (-i if reverse else i)) % 12] for i in range(12))


def diagrams():
    seen = set()
    for a in combinations(range(12),4):
        other = set(range(12)) - set(a)
        for b in combinations(sorted(other),4):
            w = tuple(0 if i in a else 1 if i in b else 2 for i in range(12))
            if w in seen:
                continue
            for j,rev in product(range(12),(False,True)):
                v = transform(w,j,rev)
                seen.add(v)
                seen.add(tuple((3-x) if x else 0 for x in v))
            yield w


def allowed_cut(w):
    # Fewer than four cut edges permit only one contiguous proper rim arc.
    # Choose each entire four-port piece on its cheaper side. Exclude cuts
    # that merely isolate a single rim site on either side.
    for i in range(12):
        count = [0,0,0]
        for n in range(1,11):
            count[w[(i+n-1)%12]] += 1
            if n >= 2 and sum(min(k,4-k) for k in count) <= 1:
                return False
    return True


def table(w):
    blocks = [tuple(i for i,v in enumerate(w) if v == j) for j in range(3)]
    parent = blocks[0]
    output = [0]*9
    for a,b in product(range(9), repeat=2):
        links = {}
        for group,state in ((blocks[1],a),(blocks[2],b)):
            for x,y in STATES[state]:
                u,v = group[x], group[y]
                links[u], links[v] = v,u
        for req in PORTS[:7]:
            tips = [parent[j] for j in req]
            ends = sorted((*links, *tips))
            for phase in range(2):
                circle = {}
                for j in range(phase,len(ends)+phase,2):
                    u,v = ends[j%len(ends)],ends[(j+1)%len(ends)]
                    circle[u],circle[v] = v,u
                unused = set(ends)
                paths = []
                for start in tips:
                    if start not in unused:
                        continue
                    u = start
                    while True:
                        v = circle[u]
                        unused.remove(u)
                        unused.remove(v)
                        if v not in links:
                            break
                        u = links[v]
                    paths.append(tuple(sorted((parent.index(start),parent.index(v)))))
                if not unused:
                    state = STATES.index(tuple(sorted(paths)))
                    output[state] |= 1 << (9*a + b)
    return tuple(output)


@lru_cache(None)
def child_mask(a,b):
    return sum(1 << (9*i+j) for i,j in product(range(9),repeat=2)
               if (a >> i & 1) and (b >> j & 1))


def project(t,a,b):
    use = child_mask(a,b)
    return sum(1<<i for i,x in enumerate(t) if x & use)


def main():
    parser = ArgumentParser()
    parser.add_argument('--all', action='store_true', help='continue after first failure')
    args = parser.parse_args()
    histogram = Counter()
    first = True
    for w in diagrams():
        histogram['orbits'] += 1
        if not allowed_cut(w):
            continue
        histogram['admissible'] += 1
        t = table(w)
        for a,b in product((FULL ^ (1<<i) for i in range(6,9)), repeat=2):
            z = project(t,a,b)
            histogram['tests'] += 1
            if z & 63 != 63 or z.bit_count() < 8:
                histogram['failed strong'] += 1
                if first:
                    print('first', w, a,b,z, [i for i in range(9) if not z>>i&1],flush=True)
                    first = False
                if not args.all:
                    print(histogram)
                    return
    print(histogram)


if __name__ == '__main__':
    main()
