"""Independent check by chosen physical rim EDGE subsets and component unions."""

from collections import Counter
from itertools import combinations, product


TIPS = tuple(range(4))
STATES = tuple((pair,) for pair in combinations(TIPS, 2)) + (
    ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
LOCAL = {}
for idx, pairs in enumerate(STATES):
    mask = sum(1 << x for pair in pairs for x in pair)
    LOCAL.setdefault(mask, []).append((idx, pairs))
PROFILE = {(i, j): sum(1 << (3 * a + b) for a, b in product(range(3), repeat=2)
                       if i != 6 + a and j != 6 + b)
           for i, j in product(range(9), repeat=2)}


def raw_diagrams():
    sites = set(range(12))
    for parent in combinations(range(12), 4):
        for child in combinations(sorted(sites.difference(parent)), 4):
            yield ''.join('P' if i in parent else 'X' if i in child else 'Y'
                          for i in range(12))


def representatives():
    remaining = set(raw_diagrams())
    assert len(remaining) == 34650
    while remaining:
        s = next(iter(remaining))
        orbit = set()
        for t in (s, s[::-1], s.translate(str.maketrans('XY', 'YX')),
                  s.translate(str.maketrans('XY', 'YX'))[::-1]):
            for i in range(12):
                orbit.add(t[i:] + t[:i])
        assert orbit.issubset(remaining)
        remaining.difference_update(orbit)
        yield min(orbit), len(orbit)


def survives_physical_cuts(word):
    # Give each of P,X,Y to either side explicitly. Both shore sides contain
    # at least two actual rim vertices. Two base rim edges already separate.
    for k in range(2, 11):
        for start in range(12):
            inside = [((i-start) % 12 < k) for i in range(12)]
            for subset in ('', 'P', 'X', 'Y', 'PX', 'PY', 'XY', 'PXY'):
                if sum((s in subset) != t for s, t in zip(word, inside)) < 2:
                    return False
    return True


def physical_edge_masks():
    result = []
    for chosen in range(1, (1 << 12) - 1):
        selected = [(chosen >> i) & 1 for i in range(12)]
        # Site i--(i+1) is present exactly when selected[i]=1.
        tips = [i for i in range(12) if selected[i] != selected[i-1]]
        if len(tips) < 6:
            continue
        owner = [-1] * 12
        k = 0
        for i in tips:
            if selected[i]:
                j = (i + 1) % 12
                while selected[j]:
                    j = (j + 1) % 12
                owner[i] = owner[j] = k
                k += 1
        result.append((sum(1 << i for i in tips), owner, k, chosen.bit_count()))
    return result


def verify(word, edge_masks, transition_tables=False):
    groups = [[i for i in range(12) if word[i] == letter] for letter in 'PXY']
    subset = [{sum(1 << group[i] for i in TIPS if (m >> i) & 1): m
               for m in LOCAL} for group in groups]
    bits = [sum(1 << i for i in group) for group in groups]
    attained = [0] * 9  # For each output, a bit per omitted-double profile.
    costs = {}
    steps = [0] * 9
    transfers, pulse_transfers = [0] * 9, [0] * 9
    for tipmask, owner, size, cost in edge_masks:
        patterns = [lookup.get(tipmask & bit) for bit, lookup in zip(bits, subset)]
        if None in patterns:
            continue
        p, x, y = patterns
        for (ix, left), (iy, right) in product(LOCAL[x], LOCAL[y]):
            # Connect whole components of the actual chosen rim edge subgraph.
            # A union within one component closes a circuit with no parent end.
            components = list(range(size))
            closed = False
            for group, pairs in ((groups[1], left), (groups[2], right)):
                for a, b in pairs:
                    u, v = components[owner[group[a]]], components[owner[group[b]]]
                    if u == v:
                        closed = True
                        break
                    components = [u if z == v else z for z in components]
                if closed:
                    break
            if closed:
                continue
            by_component = {}
            for j in TIPS:
                if p & (1 << j):
                    by_component.setdefault(components[owner[groups[0][j]]], []).append(j)
            assert set(by_component) == set(components)
            assert all(len(ends) == 2 for ends in by_component.values())
            state = tuple(sorted(tuple(ends) for ends in by_component.values()))
            index = STATES.index(state)
            attained[index] |= PROFILE[ix, iy]
            transfers[index] |= 1 << (9 * ix + iy)
            key = index, ix, iy
            if key in costs:
                assert costs[key] < 13 and costs[key] + cost == 12
                if abs(cost - costs[key]) == 2:
                    steps[index] |= PROFILE[ix, iy]
                    pulse_transfers[index] |= 1 << (9 * ix + iy)
                costs[key] = 13
            else:
                costs[key] = cost
    for bit in range(9):
        have = [bool(a & (1 << bit)) for a in attained]
        assert all(have[:6]) and sum(have[6:]) >= 2, (word, bit, have)
    full_child_failures = 0
    for omitted in range(3):
        left_free = sum(1 << (3 * i + omitted) for i in range(3))
        right_free = sum(1 << (3 * omitted + j) for j in range(3))
        for alternatives in (left_free, right_free):
            full_child_failures += sum(not (a & alternatives) for a in attained[6:])
    local_steps = [sum(bool(s & (1 << mask)) for s in steps[:6]) for mask in range(9)]
    if transition_tables:
        return transfers, pulse_transfers
    return sum(a.bit_count() for a in attained[6:]), full_child_failures, local_steps


def main():
    count = Counter()
    step_counts = Counter()
    masks = physical_edge_masks()
    for word, multiplicity in representatives():
        count['orbits'] += 1
        if survives_physical_cuts(word):
            count['surviving orbits'] += 1
            count['surviving labelled words'] += multiplicity
            count['minimal profile pairs'] += 9
            doubles, misses, local_steps = verify(word, masks)
            count['double successes'] += doubles
            count['missing doubles with one full child'] += misses
            step_counts.update(local_steps)
    print(dict(sorted(count.items())))
    print('single requests with a fixed-child two-edge change per profile:',
          dict(sorted(step_counts.items())))


if __name__ == '__main__':
    main()
