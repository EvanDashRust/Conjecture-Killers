"""Check the residual two-hole words in TreeCover.md. Python 3.10+, no packages."""
from itertools import combinations, product


def maximum_packing(n, eligible):
    """Maximum disjoint consecutive triples via prefix dynamic programming."""
    best = [0] * (n + 1)
    for right in range(3, n+1):
        best[right] = best[right-1]
        if eligible(right-2, right):
            best[right] = max(best[right], 1+best[right-3])
    return best[n]


def words(n):
    sites = set(range(1, n+1))
    for holes in ({2, 3}, {3, 4}):
        marked = sites - holes
        candidates = sorted(marked - {1})
        for bits in product((0, 1), repeat=len(candidates)):
            owner = {1} | {i for i, b in zip(candidates, bits) if b}
            if any((i+d in owner) for i in owner for d in (2, 6)):
                continue
            free = (marked - owner) | {1}
            if maximum_packing(n, lambda i, j: i in free and j in free) > n//3-3:
                continue
            if maximum_packing(n, lambda i, j:
                               (i in owner and j in free) or
                               (j in owner and i in free)) > 2:
                continue
            yield free, owner


def arc(a, b):
    step = 1 if a <= b else -1
    return list(range(a, b+step, step))


def route(i, j, owner):
    """Find a seven-vertex interior, with 0 denoting the extra owner."""
    if j-i == 6:
        return "direct"
    for u, v in product(sorted(owner), repeat=2):
        interior = arc(i, u) + [0] + arc(v, j)
        if len(interior) == len(set(interior)) == 7:
            return f"{u}/{v}"
    return None


def verify(n):
    count = 0
    for free, owner in words(n):
        word = "".join("!" if i in free & owner else "A" if i in free else
                       "V" if i in owner else "X" for i in range(1, n+1))
        for triad in combinations(sorted(free), 3):
            paths = [route(i, j, owner) for i, j in combinations(triad, 2)]
            if all(paths):
                print(f"{word:14}  {triad!s:12}", *paths)
                count += 1
                break
        else:
            raise AssertionError(f"Missing triad for {word}")
    return count


if __name__ == "__main__":
    print("word            triad         ij ik jk (contact positions or direct)")
    counts = [verify(n) for n in (11, 14)]
    if counts != [5, 9]:
        raise AssertionError(f"Unexpected residual counts {counts}")
    print("All 14 words support an eight-edge triad.")
