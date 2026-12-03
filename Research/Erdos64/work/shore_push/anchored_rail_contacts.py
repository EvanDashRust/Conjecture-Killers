"""Search complete opposite-rim matchings at the synchronized uncharged scale."""
from itertools import combinations
import argparse


def dyadic(n):
    return n >= 4 and not n & (n - 1)


def pair_lengths(p, q, i, j, x, y):
    gap = abs(j-i) + abs(y-x)
    return gap + 2, p + q + 4 - gap


def admissible(p, q, i, j, x, y):
    return all(not dyadic(n) for n in pair_lengths(p,q,i,j,x,y))


def first_matching(p):
    rows = range(p+1)
    choices = [sum(1 << y for y in rows if (i-y)%2 == 0) for i in rows]
    compat = {(i,x,j): sum(1 << y for y in rows if y != x and
                            (j-y)%2 == 0 and admissible(p,p,i,j,x,y))
              for i in rows for x in rows if (i-x)%2 == 0 for j in rows if j!=i}
    result = [-1] * (p+1)
    nodes = 0
    def solve(live, masks):
        nonlocal nodes
        nodes += 1
        if not live:
            return True
        i = min(live, key=lambda j: masks[j].bit_count())
        if not masks[i]:
            return False
        others = [j for j in live if j != i]
        avail = masks[i]
        while avail:
            bit = avail & -avail
            x = bit.bit_length() - 1
            avail ^= bit
            rest = masks.copy()
            for j in others:
                rest[j] &= compat[i,x,j]
            result[i] = x
            if solve(others,rest):
                return True
        return False
    ok = solve(list(rows), choices)
    if ok:
        assert sorted(result) == list(rows)
        assert all(admissible(p,p,i,j,result[i],result[j]) for i,j in combinations(rows,2))
    return nodes, result if ok else None


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('p',type=int,nargs='+')
    for p in parser.parse_args().p:
        print(p, *first_matching(p),flush=True)
