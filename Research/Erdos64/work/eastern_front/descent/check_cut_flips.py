"""Small local checks for the cut-flip comparison."""
from itertools import product


def phi(d):
    return min(2, max(0, d - 1))


def weight(xs):
    return len(xs) - len(set(xs))


def flip_checks():
    k = 16
    counts = []
    for size in (2, 3):
        count = 0
        for labels in product((0, 1), repeat=size):
            for colors in product(range(k), repeat=size):
                if size == 2 and len(set(labels)) == 2 and colors[0] == colors[1]:
                    continue
                result = sum(
                    weight([x ^ (c == i) for x, c in zip(labels, colors)])
                    for i in range(k)
                )
                assert result >= 2 * (size - 1) + (k - 4) * weight(labels)
                count += 1
        counts.append(count)
    print("Checked colorings on pair and triple labels", counts)

    # Own color fixed at 0 by symmetry. No gain from new crossing edges
    # is used. At degree >=4 retain four designated neighbors only.
    counts = []
    for d in range(5):
        count = 0
        for cs in product(range(k), repeat=d):
            if d == 4 and len(set(cs)) < 4:
                continue
            result = sum(phi(d - cs.count(i)) for i in range(1, k))
            assert result >= (k - 1) * phi(d) - (d if d in (2, 3) else 0)
            count += 1
        counts.append(count)
    print("Checked center colorings at degrees 0 to 4", counts)

    for d in range(5):
        assert 15 * (2 - phi(d)) + (d if d in (2, 3) else 0) <= 10 * (4 - d)
        assert d * (d - 1) // 2 <= 3 * phi(d)
    print("Checked the deficit charge and clique charge")


if __name__ == "__main__":
    flip_checks()
