"""Two exceptional endpoint thetas on a globally longest alternating path."""

from itertools import product


ORDER = 101
OFFSETS = (1, -1, 3, -3, 13, -13)


def turn(v):
    return 2 if v % 2 == 0 else 1


def involution():
    slots = [{} for _ in range(ORDER)]

    def reserve(v, w, s):
        assert w in {(v + offset) % ORDER for offset in OFFSETS}
        assert w not in slots[v] and s not in slots[v].values()
        slots[v][w] = s

    reserve(0, 1, 0)
    reserve(100, 99, 0)
    for v in range(1, 100):
        reserve(v, v - 1, 0)
        reserve(v, v + 1, turn(v))

    # Right end and its two pivots. The left choices are the reflection in the
    # spine. At the left pivots the backwards incoming port is the slot on v+1.
    for v, w, s in [(100, 87, 2), (100, 97, 4), (87, 100, 4), (97, 100, 3),
                    (0, 13, 2), (0, 3, 4), (13, 0, 3), (3, 0, 4)]:
        reserve(v, w, s)

    for v, chosen in enumerate(slots):
        unused = iter(sorted(set(range(6)) - set(chosen.values())))
        for w in sorted({(v + d) % ORDER for d in OFFSETS} - set(chosen)):
            reserve(v, w, next(unused))

    mate = {(v, s): (w, slots[w][v]) for v in range(ORDER) for w, s in slots[v].items()}
    assert len(mate) == 6 * ORDER
    assert all(mate[partner] == site and site[0] != partner[0] for site, partner in mate.items())
    return slots, mate


def distance(x, y):
    return min((x-y) % 6, (y-x) % 6)


def spectrum(slots, circuit):
    assert len(circuit) == len(set(circuit))
    lengths = {len(circuit)}
    for j, v in enumerate(circuit):
        first = slots[v][circuit[j-1]]
        last = slots[v][circuit[(j+1) % len(circuit)]]
        s = distance(first, last)
        assert 1 <= s <= 3
        lengths = {x + y for x, y in product(lengths, {s, 6-s})}
    return lengths


def main():
    slots, mate = involution()
    spine = list(range(ORDER))
    assert all(mate[v, slots[v][v+1]][0] == v+1 for v in range(100))
    assert all(distance(slots[v][v-1], slots[v][v+1]) == turn(v) for v in spine[1:-1])
    charts = [list(range(87,101)), list(range(97,101)), list(range(87,98)) + [100]]
    targets = [set(range(37,76,2)), set(range(11,22,2)), set(range(34,63,2))]
    for reflect, end, expected_returns in [(False,100,{87,97}), (True,0,{3,13})]:
        assert {mate[end,s][0] for s in (2,4)} == expected_returns
        for circuit, target in zip(charts, targets):
            physical = spectrum(slots, [100-v for v in circuit] if reflect else circuit)
            assert physical == target and not any(x & (x-1) == 0 for x in physical)
    print('606 paired sites; alternating Hamilton spine; both ends: 37..75 odd, 11..21 odd, 34..62 even.')


if __name__ == '__main__':
    main()
