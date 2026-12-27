"""Cross-check the exact placements, not only the counts. Place both checkers alongside."""
from collections import Counter

import check_hexagon_independent as independent
import check_hexagon_parallel as release


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    original = list(release.patterns())
    direct = tuple(release.direct(i) for i in range(1, 6))
    assert set(original) == set(independent.templates())
    assert len(original) == len(set(original)) == 111
    assert release.LAST == independent.AGES == 57
    counts = Counter()
    left = Counter()
    for shape in original + [direct]:
        arms = [(n, x) for n, (_, _, exits) in enumerate(shape) for x in exits]
        kind = "five-direct" if len(shape) == 5 else (
            "fresh" if any(c for u, c, e in shape) else "four-direct")
        planned = {
            tuple(state[a] for a in arms): state for state in independent.outcomes(shape)
        }
        for record in release.placements(shape):
            vector = tuple((i, t, f) for i, f, t, z in record)
            state = planned.pop(vector)
            release_hit = bool(release.dyadic(release.expand(*release.edges(shape, record))))
            independent_hit = independent.physical_dyadic(independent.physical(shape, state))
            assert release_hit == independent_hit, (shape, record)
            counts[kind] += 1
            if not release_hit:
                left[kind] += 1
        assert not planned
    print("Shapes agree. All physical tests agree row by row.")
    for name in sorted(counts):
        print(name, "placements", counts[name], "remaining", left[name])


def near():
    rows = [((1,4,1),(5,3,t),(1,3,1),(2,5,2)) for t in (1,2)]
    rows.append(((3,3,1),(2,4,1),(1,5,2),(4,3,2)))
    shape = tuple(release.direct(i) for i in independent.LABELS)
    tested = 0
    for ordered in rows:
        records = [(i, f, t, (i-1)//2+int(i%2 == 0 and t == 1)) for i, f, t in ordered]
        state = {(u, s): (i, t, f) for u, (s, (i, f, t))
                 in enumerate(zip(independent.LABELS, ordered))}
        safe = {extra for extra in independent.STATES if 2 <= extra[0] <= 23
                and all(independent.simultaneous(extra, a) is not None for a in state.values())}
        for x in release.ROWS:
            j, f, t, z = x
            if not 2 <= j <= 23 or any(release.segment(x, r) is None for r in records):
                continue
            a = (j, t, f)
            safe.remove(a)
            assert independent.physical_dyadic(independent.physical(shape, state, additional=a))
            tested += 1
        assert not safe
    assert tested == 543
    print("Near alternate domains agree. All", tested, "have independent physical witnesses.")


if __name__ == "__main__":
    main()
    near()
