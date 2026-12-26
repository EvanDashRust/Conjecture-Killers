"""Check the mixed-gap construction in signed_path_cover.md.

From this directory run python signed_gap_check.py (without -O).
Only the farthest-extension choice is tested. This does not check the
random pivot experiments or prove any uniform bound.

The path vertices are 0,...,n-1. An interval [a,b] represents chord
(a-1,b) with fundamental path edges a,...,b. Its stored value is the
fundamental bit class, ODD or EVEN, independently for every chord.
"""

from collections import Counter
from itertools import product
from random import Random
import sys

ODD, EVEN = 1, 2
SEED = 613


def groups(intervals):
    """Components of the closed edge-index interval intersection graph."""
    out = []
    for a, b in sorted(intervals):
        if not out or out[-1][1] < a:
            out.append([a, b])
        else:
            out[-1][1] = max(out[-1][1], b)
    return out


def cycle_edges(chain):
    """Take the actual binary sum and check that it is one simple cycle."""
    edges = set()
    for a, b in chain:
        edges.symmetric_difference_update([(a - 1, b)] +
                                          [(u - 1, u) for u in range(a, b + 1)])
    neighbors = {}
    for x, y in edges:
        neighbors.setdefault(x, []).append(y)
        neighbors.setdefault(y, []).append(x)
    assert neighbors and all(len(row) == 2 for row in neighbors.values()), (chain, edges)
    cur = next(iter(neighbors))
    seen = set()
    while cur not in seen:
        seen.add(cur)
        cur = next((v for v in neighbors[cur] if v not in seen), cur)
    assert len(seen) == len(neighbors), (chain, edges)
    return edges


def check(chords):
    overall = groups(chords)
    odd = groups(i for i in chords if chords[i] == ODD)
    even = [i for i in chords if chords[i] == EVEN]
    load = Counter()
    gaps = 0
    for (_, left), (right, _) in zip(odd, odd[1:]):
        if not any(a <= left and b >= right for a, b in overall):
            continue
        if any(a <= left and b >= right for a, b in even):
            continue
        gaps += 1
        # Ties, including endpoint choices, use insertion order.
        chain = [next((a, b) for (a, b), bit in chords.items()
                      if bit == ODD and b == left)]
        pos = left
        while pos < right:
            nxt = max((i for i in even if i[0] <= pos < i[1]), key=lambda i: i[1])
            pos = nxt[1]
            chain.append(nxt)
        chain.append(next((a, b) for (a, b), bit in chords.items()
                          if bit == ODD and a == right))
        assert all(chain[i][1] < chain[j][0] for i in range(len(chain))
                   for j in range(i + 2, len(chain))), chain
        load.update(cycle_edges(chain))
    maximum = max(load.values(), default=0)
    assert maximum <= 3, (chords, load)
    return gaps, maximum


def six_sites():
    intervals = [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]
    for values in product([0, ODD, EVEN], repeat=len(intervals)):
        yield {i: j for i, j in zip(intervals, values) if j}


def random_cases():
    rand = Random(SEED)
    for _ in range(10_000):
        n = rand.randrange(16, 100)
        chords = {}
        for a in range(1, n - 1):
            if rand.random() < 0.7:
                # Python evaluates the assignment's right side first.
                bit = ODD if rand.random() < 0.25 else EVEN
                chords[a, min(a + rand.randrange(1, 5), n - 1)] = bit
        yield chords


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are checked")
    print("Reproduce from work/astra63 with python signed_gap_check.py")
    print("Python", sys.version.split()[0])
    print("Scope is the mixed-gap construction only, using farthest extension.")
    print("Check nonconsecutive edge disjointness, a connected 2-regular sum per gap,")
    print("and simultaneous load at most 3 on path edges and chords.")
    print("The larger local samples use 16 to 99 sites and seed", SEED)
    total = 0
    for label, cases in [("Exhaustive six sites", six_sites()),
                         ("Sampled larger cases", random_cases())]:
        count = chains = max_gaps = max_load = 0
        for case in cases:
            gaps, load = check(case)
            count += 1
            chains += gaps
            max_gaps = max(max_gaps, gaps)
            max_load = max(max_load, load)
        print(label, "cases", count, "chains", chains,
              "max gaps", max_gaps, "max load", max_load)
        total += chains
    print("PASS. Total mixed chains checked", total)


if __name__ == "__main__":
    main()
