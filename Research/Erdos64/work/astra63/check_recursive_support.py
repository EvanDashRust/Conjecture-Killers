"""Physical contact stress tests of recursive_color. Pure finite controls.

All retained projected cycles have four parts and share the prescribed
end contacts. This tests only support and connector nesting, not prices,
valuation, order comparison, or dyadic exclusion of the ambient gadget.
"""

from collections import Counter
from itertools import product


def compose(*paths):
    result = []
    for path in paths:
        if result:
            assert result[-1] == path[0]
        result.extend(path[int(bool(result)) :])
    assert len(result) == len(set(result)), result
    return result


def edge_data(i, left, right, first, second, trivial, depth):
    a = [("B", i, k, 0) for k in range(depth + 1)]
    b = [("B", i, k, 1) for k in range(depth + 1)]

    def connector(part, target, side):
        if part[0] == "H":
            # One or two physical edges, always positive.
            if (side + i) % 2:
                return [part, target]
            return [part, ("outer", i, side), target]
        if trivial:
            return [target]
        # Every incidence in a tree part uses the same tree contact.
        return [part, target]

    if first:
        left, right = right, left
    A, B = connector(left, a[0], 0), connector(right, b[0], 1)
    return (left, right, A, B, a, b, second)


def cycle(rows, depth, stats):
    active_edges = set()
    owners = {}
    tip_types = {}
    site_rows = {}
    for i, (p, q, L, R, a, b, _) in enumerate(rows):
        assert p != q
        key = frozenset([p, q])
        assert key not in active_edges
        active_edges.add(key)
        assert L[-1] == a[depth] and R[-1] == b[depth]
        line = compose(L, [a[depth], b[depth]], R[::-1])
        for v in line[1:-1]:
            assert v[0] not in ("H", "T")
        for v in line:
            site_rows.setdefault(v, []).append(i)
        for part, reach in [(p, L), (q, R)]:
            site = reach[0]
            if part[0] == "H":
                assert site == part and len(reach) > 1
            if site in tip_types:
                assert tip_types[site] and len(reach) > 1
                stats["shared_positive_tips"] += 1
            owners[site] = part
            tip_types[site] = len(reach) > 1
    for v, visits in site_rows.items():
        if len(visits) > 1:
            assert v in owners
    # Unique projected four-cycle, including zero length turns.
    previous, actual = next(iter(set(rows[0][:2]) & set(rows[2][:2]))), []
    start = previous
    for i in (0, 1, 3, 2):
        p, q, L, R, a, b, _ = rows[i]
        segment = compose(L, [a[depth], b[depth]], R[::-1])
        if p == previous:
            previous = q
        else:
            assert q == previous
            previous = p
            segment.reverse()
        if actual and actual[-1] != segment[0]:
            assert owners[actual[-1]] == owners[segment[0]]
            actual.append(("turn", depth, i))
        if actual and actual[-1] == segment[0]:
            segment = segment[1:]
        actual.extend(segment)
    assert previous == start
    if actual[-1] == actual[0]:
        actual.pop()
    else:
        assert owners[actual[-1]] == owners[actual[0]]
    assert len(actual) == len(set(actual))
    stats["simple_lifts"] += 1


def next_rows(rows, stage, mode, sigmas, stats):
    # Retain the part pair on one side of a square, regardless of orientation.
    reds = set()
    blues = set()
    for i, (p, q, *_) in enumerate(rows):
        if mode == 0:
            held = {0, 1} if i < 2 else {2, 3}
        else:
            held = {0, 2} if i % 2 == 0 else {1, 3}
        j = next(iter(held - {i}))
        reds.update({p, q} & set(rows[j][:2]))
    out = []
    for i, (p, q, L, R, a, b, back) in enumerate(rows):
        assert (p in reds) != (q in reds)
        if q in reds:
            p, q, L, R = q, p, R, L
        sigma = sigmas[i]
        if sigma == p:
            stats["discard_equal_first"] += 1
            return None
        blues.update([q, sigma])
        if sigma == q:
            stats["equal_omitted_label"] += 1
        # Deliberately pass the omitted opposite core port, using a
        # separate route inside this record. Never use its connector.
        new_L = compose(L, [L[-1], R[-1], a[stage + 1]])
        if len(R) == 1:
            stats["passed_omitted_blue_tree_tip"] += 1
        if back:
            new_R = [sigma, ("inner", i, stage), b[stage + 1]]
        else:
            new_R = [sigma, b[stage + 1]]
        out.append((p, sigma, new_L, new_R, a, b, back))
    if reds & blues:
        stats["discard_red_blue_collision"] += 1
        return None
    return out


def main():
    stats = Counter()
    depth = 3
    # Initial family has two tree parts and two single-label parts,
    # or four tree parts. All colors at every later level may be reused.
    for trees, trivial in product((False, True), repeat=2):
        for start_flips in product((0, 1), repeat=4):
            base = []
            for i in range(4):
                x = ("T", i // 2)
                y = ("T", 2 + i % 2) if trees else ("H", i % 2)
                base.append(edge_data(i, x, y, start_flips[i], i % 2, trivial, depth))
            cycle(base, 0, stats)
            for modes in product((0, 1), repeat=depth):
                for labels in product((0, 1, 2), repeat=depth):
                    current = base
                    for j, (mode, offset) in enumerate(zip(modes, labels)):
                        # Reuse two labels per square. Rows fixed means
                        # column names are replaced and conversely.
                        sigmas = [
                            ("H", 2 * offset + (i // 2 if mode else i % 2))
                            for i in range(4)
                        ]
                        current = next_rows(current, j, mode, sigmas, stats)
                        if current is None:
                            break
                        cycle(current, j + 1, stats)
                    else:
                        stats["depth_three"] += 1
    for key in sorted(stats):
        assert stats[key] > 0
        print(key, stats[key])
    print("all_valid_lifts_simple")


if __name__ == "__main__":
    main()
