"""Finite necessary-condition checks for v_local_strips and v_core_rims.

The modular tests relax all large powers to their residues, and do not
replace the graph, transport, or comparison arguments.
"""
from itertools import combinations, product
from functools import lru_cache
from itertools import accumulate


@lru_cache(None)
def permits(distance, left, right):
    # A surviving pair has a preceding power, even for t=1 and a
    # multiple of four for t>=2. Use only these necessary conditions.
    modulus = 2 if distance == 1 else 4
    return any((left + right + u) % modulus == 0
               for u in range(distance // 2, distance))


def feasible(vertices, tests):
    previous = [[] for _ in range(vertices)]
    for i, j, d in tests:
        previous[j].append((i, d))
    assigned = []

    def dfs(i):
        if i == vertices:
            return True
        for z in range(4):
            if all(permits(d, assigned[j], z) for j, d in previous[i]):
                assigned.append(z)
                if dfs(i + 1):
                    return True
                assigned.pop()
        return False

    return dfs(0)


def check_word(word):
    positions = list(accumulate([0] + [int(c) for c in word]))
    return feasible(len(positions), [
        (i, j, positions[j] - positions[i])
        for i, j in combinations(range(len(positions)), 2)
    ])


def closed_chain(lengths):
    # A cycle traversing the given bare links. Internal vertices of
    # links are armed. Each of the two arcs can be used separately.
    n = sum(lengths)
    if n < 3 or n & (n - 1) == 0:
        return False
    pos = []
    base = 0
    for length in lengths:
        pos.extend(range(base + 1, base + length))
        base += length
    tests = []
    for i, j in combinations(range(len(pos)), 2):
        d = pos[j] - pos[i]
        tests.extend([(i, j, d), (i, j, n - d)])
    return feasible(len(pos), tests)


def check_entrance():
    survivors = []
    for weight in (2, 3):
        for g in range(3, 9):
            if 2 * weight % g:
                continue
            for k, a, b in product(range(1, 7), range(1, 4), range(1, 4)):
                if (a - b - weight * k) % g:
                    continue
                if closed_chain((a,) + (weight,) * k + (b,)):
                    survivors.append((weight, g, k, a, b))
    assert survivors == [(3, 3, 1, 1, 1)], survivors
    print("Entrance residues (w,g,k,a,b)", survivors)


def check_words():
    for forbidden in ("11", "121", "222", "1221"):
        assert not check_word(forbidden), forbidden
    assert not feasible(3, [(0, 1, 2), (0, 2, 2), (1, 2, 2)])
    assert not feasible(2, [(0, 1, 2), (0, 1, 4)])
    print("Excluded 11,121,222,1221, three neighbors and hexagon")
    for n in range(7):
        words = ["".join(v) for v in product("12", repeat=n)
                 if check_word("".join(v))]
        if n == 6:
            assert not words
        print(n, "gaps", len(words), "candidates", words)


def avoids(low, count):
    high = 2 * low - count
    return (1 << (low - 1).bit_length()) > high


def check_terminals():
    n = 12
    for p, q, r, x, y in product(range(1, n + 1), repeat=5):
        if avoids(p + q + x, 3) and avoids(q + r + y, 3):
            assert not avoids(p + r + x + y, 4)
    print(n**5, "triple-terminal tests")


if __name__ == "__main__":
    check_words()
    check_entrance()
    check_terminals()
