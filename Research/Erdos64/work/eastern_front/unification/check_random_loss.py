"""Read check_random_masks.cpp output and verify remaining clean single costs."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import sys
from check_full_duals import bits, certified, triples


def partitions(w):
    contacts = [i for i,c in enumerate(w) if c in "VD"]
    holes = [i for i,c in enumerate(w) if c == "X"]

    def go(sites):
        if not sites:
            yield []
            return
        i = sites[0]
        for p in go(sites[1:]):
            yield [1 << i] + p
        for j in sites[1:]:
            if j-i in (2,6,14,30):
                continue
            if any(max(i,a) < min(j,b) and abs(i-a)+abs(j-b) in (0,4,12,28)
                   for a,b in combinations(contacts,2)):
                continue
            for p in go([u for u in sites[1:] if u != j]):
                yield [bits([i,j])] + p

    return go(holes)


def loss(word):
    n = len(word)
    full = (1 << n)-1

    @lru_cache(None)
    def expectation(blocks, mask):
        if not blocks:
            return n//3 - triples(full ^ mask)
        p = Q(1,6) if blocks[0].bit_count() == 2 else Q(3,16)
        return ((1-p)*expectation(blocks[1:], mask)
                + p*expectation(blocks[1:], mask | blocks[0]))

    return max(expectation(tuple(p), 0) for p in partitions(word))


def check(word, f, g):
    r, d, x = len(word) % 3, word.count("D"), word.count("X")
    assert f+g == len(word)//3-x+r+d-2 and 0 <= g <= d <= 2
    if loss(word) <= Q(1,3):
        return "expectation"
    if certified(word,g+1):
        return "excluded"
    raise ValueError((word, f, g, loss(word)))


def main():
    totals = Counter()
    rows = Counter()
    for line in sys.stdin:
        w, f, g = line.split()
        method = check(w,int(f),int(g))
        case = len(w)%3, w.count("D"), w.count("X")
        rows[case] += 1
        totals[case,method] += 1
    print("r d X candidates expectation excluded")
    for case in sorted(rows):
        print(*case, rows[case], *(totals[case,key]
              for key in ("expectation","excluded")))
    print("total candidates", sum(rows.values()))


if __name__ == "__main__":
    main()
