"""Clean singles with two dual ends and no unmarked sites at C = 1, r = 2."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "review"))
from check_short_singles import bits, certified, owners, pack, routes, triples


def five_ports(paths):
    """All even states at five ports. Paths index ports in increasing order."""
    later = defaultdict(set)
    for a, b in paths:
        later[a].add(b)

    def simultaneous(a, b, c, d):
        choices = ((a, b, c, d), (a, c, b, d), (a, d, b, c))
        return any(not (x & y) for i, j, k, l in choices
                   for x in paths[i, j] for y in paths[k, l])

    def extend(used, pool):
        if len(used) == 5:
            return True
        if len(used) + len(pool) < 5:
            return False
        for t in sorted(pool):
            if all(simultaneous(*triple, t) for triple in combinations(used, 3)):
                if extend(used + [t], pool & later[t]):
                    return True
        return False

    return extend([], {p for pair in paths for p in pair})


def two_and_triangle(paths):
    """Two fixed paths plus three alternative paths of one label."""
    for a, b, c in combinations(sorted({p for pair in paths for p in pair}), 3):
        if any(pair not in paths for pair in [(a,b), (a,c), (b,c)]):
            continue
        for left, right in combinations(paths.values(), 2):
            for x in left:
                for y in right:
                    if x & y:
                        continue
                    if all(any(not (x | y) & z for z in paths[pair])
                           for pair in [(a,b), (a,c), (b,c)]):
                        return True
    return False


def four(word):
    paths = defaultdict(list)
    for path in routes(word):
        assert len(path) == len(set(path)) == 7 and 0 < path[0] < path[-1]
        assert all(word[p-1] in 'DA' for p in (path[0], path[-1]))
        for a,b in zip(path,path[1:]):
            if min(a,b) == 0:
                assert word[max(a,b)-1] in 'DV'
            else:
                assert abs(a-b) == 1
        paths[path[0], path[-1]].append(bits(path))
    return five_ports(paths) or two_and_triangle(paths)


def star(word, target):
    n = len(word)
    free = sum(1 << i for i,x in enumerate(word) if x in "AD")
    for width in range(7, n+1):
        for lo in range(n-width+1):
            end = lo + width
            outside = triples(free & ((1 << lo)-1)) + triples(free >> end)
            contacts = [i for i in range(lo, end) if word[i] in "VD"]
            leaves = [i for i in range(lo, end) if word[i] in "AD"
                      and any(abs(i-a) == 2 for a in contacts)]
            need = target - outside
            if need > len(leaves) or need <= 0:
                continue
            good = set()
            for i,j in combinations(leaves,2):
                if j-i == 6 or any(max(i,a) < min(j,b) and abs(i-a)+abs(j-b) == 4
                                   for a,b in combinations(contacts,2)):
                    good.add((i,j))
            for chosen in combinations(leaves,need):
                if all(pair in good for pair in combinations(chosen,2)):
                    return lo+1, end, tuple(i+1 for i in chosen), outside
    return None


def candidates(n):
    count = 0
    kept = []
    for own in owners(n,2):
        count += 1
        free = ((1 << n)-1) ^ own | 1 | (1 << (n-1))
        word = ''.join('XAVD'[((free>>i)&1)+2*((own>>i)&1)] for i in range(n))
        if word > word[::-1]:
            continue
        f = max(n//3-2, triples(free), 1+triples(free & ~own))
        if n == 5:
            f = max(f, 2)
        g = n//3+1-f
        direct = free & (free >> 6)
        legs = (free & (own >> 2)) | (own & (free >> 2))
        if pack(direct,7) > g or min(2,pack(legs,3)-1) > g:
            continue
        if any(1 + min(2, max(0,pack(legs & ~((511 << i) >> 2),3)-1)) > g
               for i in range(n-6) if (direct >> i) & 1):
            continue
        if n >= 14:
            assert (direct & 1) and (direct >> (n-7)) & 1
            inside_legs = (legs & ((1 << (n-9))-1)) >> 7
            inside_direct = (direct & ((1 << (n-13))-1)) >> 7
            if 2+min(2,max(0,pack(inside_legs,3)-1)) > g:
                continue
            if 2+pack(inside_direct,7) > g:
                continue
        kept.append((word, f, g))
    return count, kept


def main():
    short = {}
    stars = {}
    print("sites masks candidates short stars")
    for n in range(2,35,3):
        count, kept = candidates(n)
        for word, f, g in kept:
            assert 0 <= g <= 3
            if g < 3:
                if certified(word,g+1):
                    continue
                assert f >= n//3 and certified(word,g)
                short[word] = (f,g)
            else:
                if four(word):
                    continue
                answer = star(word, n//3+1)
                assert answer, word
                assert certified(word,3)
                stars[word] = answer
        print(n, count, len(kept), sum(len(w)==n for w in short),
              sum(len(w)==n for w in stars))
    assert short == {'DD':(1,0), 'DAAAD':(2,0), 'DAAVD':(2,0), 'DAAVVAAD':(2,1)}
    for w in sorted(short, key=lambda w:(len(w),w)):
        print("short", w, *short[w])
    for w in sorted(stars, key=lambda w:(len(w),w)):
        print("star", w, *stars[w])


if __name__ == "__main__":
    main()
