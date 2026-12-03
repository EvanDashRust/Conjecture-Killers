"""Recurrent midpoint overlap, two rung edits, and physical orbit tracing."""
import json
from itertools import combinations


def gray_label(t, r):
    y = 0
    lo, hi = 0, r-1
    while lo < hi:
        digit = t % 4
        gray = digit ^ (digit >> 1)
        y |= ((gray >> 1) << hi) | ((gray & 1) << lo)
        t //= 4
        lo += 1
        hi -= 1
    if lo == hi:
        y |= (t % 2) << lo
    return y


def strip(r, edit):
    m = 1 << r
    orbit = [gray_label(t,r) for t in range(m)]
    assert sorted(orbit) == list(range(m))
    perm = dict(zip(orbit, orbit[1:] + orbit[:1]))
    if edit:
        a,b = orbit[0], orbit[3]
        perm[a],perm[b] = perm[b],perm[a]
    p = []
    for x in range(4*m):
        a,b = x >> (r+1), x & 1
        inner = (x >> 1) % m
        p.append((b << (r+1)) | ((perm[inner] if a == b == 0 else inner) << 1) | a)
    return p


def physical_cycles(p):
    n = len(p)
    inverse = [0]*n
    for x,y in enumerate(p):
        inverse[y] = x
    unseen = set(range(2*n))
    lengths = []
    while unseen:
        initial = next(iter(unseen))
        current, rail = initial, True
        length = 0
        while current in unseen:
            unseen.remove(current)
            length += 1
            if rail:
                current ^= 1
            elif current < n:
                current = n+p[current]
            else:
                current = inverse[current-n]
            rail = not rail
        assert current == initial and rail
        lengths.append(length)
    return sorted(lengths)


def other_dyadic(p):
    for x,y in combinations(range(len(p)),2):
        d = y-x + abs(p[y]-p[x])+2
        if d & (d-1) == 0:
            return [x,y,p[x],p[y],d]
    return None


if __name__ == "__main__":
    samples = []
    for r in range(3,10):
        clean,edited = strip(r,False),strip(r,True)
        assert sum(a != b for a,b in zip(clean,edited)) == 2
        before,after = physical_cycles(clean),physical_cycles(edited)
        assert before == [2*len(clean)] and after == sorted([24,8*((1<<r)-3)])
        samples.append(dict(sites=len(clean),aligned=before,after_two_rungs=after,
                            other_two_rung_dyadic=other_dyadic(edited)))
    print(json.dumps(samples,indent=2))
