"""Independent certificate by exhaustive sequences and ordinary finite sets.

Python 3.10+, no dependencies. The pendant table is an induction
certificate. There is no bit arithmetic for distances, no grouping
of partial strands by state and no domination pruning of tree masks.
"""
from itertools import combinations, combinations_with_replacement, product
from functools import cache

bad = {2, 6, 14}
empty = frozenset()
# Each entry lists its weight first, then all distances from the parent.
cert = (
    (1, 1), (2, 1, 2), (1, 2, 3), (2, 2, 3, 4),
    (1, 3, 4, 5), (2, 2, 3, 4, 5), (2, 1, 4, 5, 6),
    (1, 3, 4, 5, 6), (1, 2, 5, 6, 7), (1, 3, 4, 6, 7, 8),
    (1, 2, 4, 5, 7, 8, 9),
)
pendants = {frozenset(row[1:]): row[0] for row in cert}


def from_other_end(A, k):
    return frozenset(x + k for x in A if x + k <= 14)


@cache
def incompatible_distances(A):
    return frozenset(d - x for x in A for d in bad if d >= x)


def permitted(A, B):
    return B.isdisjoint(incompatible_distances(A))


def check_induction():
    assert all(not permitted(P, P) for P in pendants)
    symbols = {}
    for j in range(len(cert)+1):
        for branches in combinations(pendants, j):
            if not all(permitted(P, Q) for P, Q in combinations(branches, 2)):
                continue
            for mark in (empty, frozenset([0])):
                if not all(permitted(P, mark) for P in branches):
                    continue
                mask = mark.union(*branches)
                val = 2*len(mark)-1+sum(pendants[P] for P in branches)
                assert val <= 2
                assert val <= pendants.get(from_other_end(mask, 1), 0)
                symbols[mask] = max(val, symbols.get(mask, -1))
    print("inductive ceiling", max(symbols.values()), "symbols", len(symbols))
    return tuple(symbols.items())


def enumerate_words(symbols):
    links = []
    words = [()]
    for length in range(2, 22):
        extended = []
        for word, z in product(words, symbols):
            A, w = z
            if any(x + y + i in bad for i, (B, _) in
                   enumerate(reversed(word), 1) for x in A for y in B):
                continue
            if any(w + sum(t for _, t in word[i:]) < -1 for i in range(len(word)+1)):
                continue
            extended.append(word+(z,))
        words = extended
        print("strand length", length, "words", len(words))
        if length in {2, 4, 8, 16}:
            continue

        def view(word):
            return frozenset(i + x for i, (B, _) in enumerate(word, 1)
                             for x in B if i + x <= 14)

        for word in words:
            links.append((view(word), view(reversed(word)), length))
    assert not words
    return links


def join(links):
    roots = {empty}
    for h in range(1, 6):
        arrivals = {A.union(from_other_end(R, d)) for A, B, d in links
                    for R in roots if permitted(B, R)}
        roots = {A.union(B) for A, B in combinations_with_replacement(arrivals, 2)
                 if permitted(A, B)}
        print("pooled height", h, "branches", len(arrivals), "roots", len(roots))
    assert not roots


if __name__ == "__main__":
    join(enumerate_words(check_induction()))
    print("No height-five tree with individually nonpower strand lengths.")
