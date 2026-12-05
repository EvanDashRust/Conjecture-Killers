"""Upper-order audit for one subdivision in the marked-edge three-cut chain.

All inputs here are upper bounds on numbers of physical vertices in the
unsubdivided pieces. The analytic bounds and the catalog inputs are proved
or referenced in MarkedThreePoleWidth.md.
"""
from itertools import product
from collections import Counter

# (charge, order, name). T = triangle, N = nontriangle end.
ends = [(0, 3, "T"), (2, 7, "N"), (4, 7, "N")]
middles = [(2, 6, "U/Z"), (4, 8, "M")]
dirty_ends = [(e, n, "marked end") for e, n in enumerate((5, 7, 11, 13, 17))]
dirty_middles = [(e, n, "marked middle") for e, n in enumerate((4, 6, 10, 12, 16))]
rung = (0, 2, "R")


def audit():
    peaks = Counter()
    big = set()
    for number in range(4):
        # At most two ordinary nonrungs and one distinguished nonrung.
        for marked in range(-1, number + 2):
            choices = [ends] + [middles] * number + [ends]
            if marked >= 0:
                choices[marked] = dirty_ends if marked in (0, number+1) else dirty_middles
            for anchors in product(*choices):
                if sum(e for e, _, _ in anchors) > 4:
                    continue
                for gaps in product(range(4), repeat=number+1):
                    word = [anchors[0]]
                    for count, other in zip(gaps, anchors[1:]):
                        word.extend([rung] * count + [other])
                    square_edges = [i for i in range(len(word)-1)
                                    if {word[i][2], word[i+1][2]} <= {"T", "R"}]
                    if square_edges and marked >= 0:
                        continue
                    if square_edges and square_edges[-1] - square_edges[0] > 1:
                        continue
                    size = 1 + sum(n for _, n, _ in word)
                    kind = ("seam or rung" if marked < 0 else
                            "end" if marked in (0, number+1) else "middle")
                    peaks[kind] = max(peaks[kind], size)
                    if size > 25:
                        big.add(tuple(word))
    assert big
    for word in big:
        assert len(word) == 7
        first, a, r, b, s, c, last = word
        assert first == last == ends[0] and r == s == rung
        assert sorted([a, b, c]) == [dirty_middles[0], middles[0], middles[0]]
        # Order >=27 forces each cost-two, six-site upper bound to be attained.
        assert a == middles[0] or c == middles[0]
    print("Largest original orders before the end-turn test:", dict(peaks))
    print("Patterns above 25:", len(big), "each has a triangle next to a six-site middle")


if __name__ == "__main__":
    audit()
