"""Local exact length controls. Standard library, Python 3.10+."""
from itertools import combinations, product

assert __debug__


def median_tests():
    cases = 0
    sharp = 0
    for R in (4, 8, 16, 32, 64, 128):
        for l, r in product(range(1, R), repeat=2):
            if l + r >= R:
                continue
            coords = (-l, 0, r)
            prices = (R - l, R, R - r)
            for colors in product(range(2), repeat=3):
                cycles = [prices[i] + prices[j] + coords[j] - coords[i]
                          for i, j in combinations(range(3), 2)
                          if colors[i] == colors[j]]
                assert cycles and set(cycles) == {2 * R}
                cases += 1
        # With two sources, both having the full list and using BOTH
        # labels, an exact hit by a common label need not follow.
        for gap in range(1, R // 2):
            first = [(R - d, d % 2) for d in range(gap + 1)]
            last = [(R - d, 1 - (gap - d) % 2) for d in range(gap + 1)]
            sums = {p + q + gap for p, a in first for q, b in last if a == b}
            assert sums and all(v & (v - 1) for v in sums)
            sharp += 1
    print("all binary choices on three sources", cases)
    print("two-source price obstructions", sharp)


def tree_tests():
    cases = 0
    # Distinct sources on three arms of a subdivided claw.
    R = 32
    for radii in product(range(12), repeat=3):
        if radii.count(0) > 1:
            continue
        branches = [set((j, k) for k in range(v))
                    for j, v in enumerate(radii)]
        for colors in product(range(2), repeat=3):
            valid = False
            for i, j in combinations(range(3), 2):
                dist = len(branches[i] ^ branches[j])
                cost = 2 * R - radii[i] - radii[j] + dist
                if colors[i] == colors[j] and cost == 2 * R:
                    valid = True
            assert valid
            cases += 1
    print("tree median cases", cases)


def scale_tests():
    cases = 0
    for R in (1024, 2048, 4096, 8192, 16384, 32768, 65536):
        for j in range(8, 13):
            # Bin width rho R / 4. Enumerate the entire larger menu.
            width = R >> (j + 2)
            long = set(range(R - 4 * width, R + 1))
            for h in range(2, 1 + width.bit_length()):
                short = 1 << h
                if short > width:
                    continue
                for gap in range(1, width + 1):
                    assert R in {v + gap + short for v in long}
                    cases += 1
    assert cases
    print("distant-scale hits", cases)


if __name__ == "__main__":
    median_tests()
    tree_tests()
    scale_tests()
    print("PASS finite prices only")
