"""Local arithmetic for open_low_pairs.md and five_symbol_pressure.md.
Standard Python 3.10+.
"""

from itertools import combinations, permutations, product

PAIR = tuple(combinations(range(4), 2))


def table(order, colors):
    # Order m,a,b,c of the four tested positions.
    vec = dict(zip(order, (0, 1, 2, 4)))
    answer = []
    for i, j in PAIR:
        original = vec[i] ^ vec[j]
        output = set()
        for correction, assignment in zip((6, 10, 12), colors):
            if (original ^ correction).bit_count() in (0, 3, 4) and assignment in (
                1,
                2,
            ):
                output.add(assignment)
        answer.append(output)
    return answer


def groups():
    tables = [
        (order[0], table(order, colors))
        for order in permutations(range(4))
        for colors in permutations((1, 2, 3))
    ]
    tests = 0
    for (a, T), (b, U) in product(tables, repeat=2):
        if a == b:
            continue
        edges = set()
        for left, right in zip(T, U):
            edges.update(product(left, right))
        assert any((3 - i, 3 - j) in edges for i, j in edges)
        tests += 1
    print("two independent groups, ordered cases with a perfect matching", tests)


def triangle_pressure():
    count = 0
    ambiguous = 0
    for S0 in PAIR:
        S = set(S0)
        R = set(range(5)) - S
        for D0 in combinations(R, 2):
            D = set(D0)

            def bit(a, S0=S0, D=D):
                return int(a == S0[0] or a in D)

            for xyz in combinations(range(5), 3):
                X = set(xyz)
                crosses = [
                    {a, b} for a, b in combinations(X, 2) if (a in S) != (b in S)
                ]
                if not crosses:
                    continue
                assert len(crosses) == 2
                x, y = crosses
                same = (sum(map(bit, x)) % 2) == (sum(map(bit, y)) % 2)
                assert same == ((x ^ y) == D)
                count += 1
            for i, j in combinations(R, 2):
                if D == {i, j}:
                    continue
                assert bit(i) ^ bit(S0[0]) == bit(j) ^ bit(S0[1])
                ambiguous += 1
    print(
        "two-color triangle checks", count, "complementary-edge agreements", ambiguous
    )


if __name__ == "__main__":
    groups()
    triangle_pressure()
