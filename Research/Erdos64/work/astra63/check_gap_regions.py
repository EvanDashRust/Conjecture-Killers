"""Finite controls for gap_region_search.md. No global round is claimed.

unknown_widths solves all type-4 constraints on a fixed instance.
A row is (indices of unknown edges, sum of chosen prices elsewhere).
The optional column bound is for comparisons against independent enumeration.
"""
from collections import deque
from itertools import product
from math import comb
from random import Random


def avoids(lo, hi):
    """Direct next dyadic, at least four."""
    return max(4, 1 << (lo - 1).bit_length()) > hi


def hit_free(rows, widths):
    for I, b in rows:
        x = sum(widths[i] for i in I)
        if not avoids(b + x, b + 2 * x + len(I)):
            return False
    return True


def unknown_widths(n, rows, minimum, columns=None):
    """Return simultaneous lower endpoints, or None.

    Pack all initially legal offsets in the state of each constraint.
    Tuple entry 2*k+u means carry k and u ones emitted so far.
    """
    assert n >= 0 and minimum >= 3
    indices, start = [], []
    for I, b in rows:
        h = len(I)
        if not h:
            if not avoids(b, b):
                return None
            continue
        assert len(set(I)) == h and all(0 <= i < n for i in I)
        choices = tuple(2 * (h * minimum + c)
                        for c in range((b + h) // 2 + 1, b))
        if not choices:
            return None
        indices.append(tuple(I))
        start.append(choices)
    start = tuple(start)
    queue = deque([(start, 0, (0,) * n)])
    visited = {start}
    while queue:
        state, k, y = queue.popleft()
        # A zero tail works iff the existing ones plus carry weight is one.
        if all(any((j & 1) + (j >> 1).bit_count() == 1 for j in row)
               for row in state):
            result = tuple(minimum + i for i in y)
            assert hit_free(rows, result)
            return result
        if columns is not None and k >= columns:
            continue
        for bits in product(range(2), repeat=n):
            nxt = []
            for I, row in zip(indices, state):
                weight = sum(bits[i] for i in I)
                out = set()
                for j in row:
                    a = (j >> 1) + weight
                    seen = (j & 1) + (a & 1)
                    if seen <= 1:
                        out.add(2 * (a >> 1) + seen)
                if not out:
                    break
                nxt.append(tuple(sorted(out)))
            if len(nxt) != len(state):
                continue
            nxt = tuple(nxt)
            if nxt not in visited:
                # Earlier arrival gives at least as many remaining columns.
                visited.add(nxt)
                queue.append((nxt, k + 1, tuple(
                    j + (bit << k) for j, bit in zip(y, bits))))
    return None


def search_controls():
    tested = 0
    for h in range(1, 7):
        for b in range(38):
            for x in range(3 * h, 255):
                direct = avoids(b + x, b + 2 * x + h)
                power_test = any((x + c).bit_count() == 1
                                 for c in range((b + h) // 2 + 1, b))
                assert direct == power_test
                tested += 1
    print("Single-row interval equivalences", tested)
    a, b, c = ((0,), 4), ((1,), 4), ((0, 1), 5)
    assert all(unknown_widths(2, [row], 33) for row in (a, b, c))
    assert unknown_widths(2, [a, b, c], 33) is None
    positive = unknown_widths(2, [a, b, ((0, 1), 7)], 33)
    assert positive is not None
    print("Coupled three-row obstruction rejected, feasible variant", positive)
    rng = Random(64041)
    true_count = 0
    for i in range(900):
        n = 1 + i % 3
        columns = 2 + i % 2
        minimum = rng.randrange(3, 80)
        rows = []
        for _ in range(1 + i % 5):
            I = tuple(j for j in range(n) if rng.randrange(3))
            raw = rng.randrange(3, 26)
            rows.append((I, raw))
        feasible = next((p for p in product(
            range(minimum, minimum + (1 << columns)), repeat=n)
            if hit_free(rows, p)), None)
        bounded = unknown_widths(n, rows, minimum, columns)
        assert (bounded is None) == (feasible is None)
        answer = unknown_widths(n, rows, minimum)
        if feasible is not None:
            assert answer is not None
        if answer is not None:
            true_count += 1
    print("Column-bounded direct comparisons 900, unbounded feasible", true_count)


def prefix_controls():
    total = 0
    rng = Random(64042)
    for s in (128, 129, 130, 131, 200, 255, 1024):
        for R in (1, 2, 7, 100, 1 << 20):
            for _ in range(400):
                l = rng.randint(1, s // 4)
                current = 2 * l + 1
                values = set(range(l, current + 1))
                while current <= s:
                    current += rng.randint(1, R * current)
                    values.add(current)
                prefix = sorted(values)
                assert s < current <= (1 + R) * s
                assert 2 * (current - 2 * min(prefix)) >= current
                assert all(y - x <= R * x for x, y in zip(prefix, prefix[1:]))
                total += 1
    print("Gap-prefix and charge controls", total)


def region_controls():
    # Integer checks at dyadic log scales. Do not construct 2**L.
    for j in (100, 101, 200, 500, 1000, 2000):
        L = 1 << j
        S = 1 << (j // 100 + 1)
        Delta = S
        H = 8 * j
        assert H**8 <= L and 4 * S**2 * (1 + H) <= L
        assert L - 5 > 5000 * j
        assert 8 * Delta * 3 < L**4
        assert (100 * S * (L + 2))**2 <= L**6
        assert 3 * L**7 + 12 * L**15 <= L**17
        assert Delta * L**17 * S**3 < L**40
        r = L**12
        w, h = L**22, L**2000
        M = 4 * r + 1 + w
        k = 161 * M
        b = 200 * M * k
        a = 100 * b**2
        Q = comb(a + 2, 3)
        v = Q + 3 * comb(Q, 2)
        assert v <= L**585
        assert comb(v, 2) * (w + L**87) * (v - 2) < h - 2
        assert h * (1 + h * r) * L**11 < L**5000
        assert L**23 * L**40 <= L**65
    print("Extraction exponent comparisons at 6 log scales")


if __name__ == "__main__":
    search_controls()
    prefix_controls()
    region_controls()
    print("Finite predicates only. No full empty round, graph proof or Lean run.")
