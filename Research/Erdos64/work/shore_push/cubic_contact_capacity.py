"""Local upper bounds for distinct width-three donations to one target gap."""

from itertools import combinations


def fits(budget, lower):
    return any((budget + arms) & (budget + arms - 1)
               for arms in range(lower, budget + 1))


def placements(width, side):
    pairs = []
    for donor in (1, 2):
        for target in range(1, width):
            left = donor + target
            right = 3 + width - left
            matched, other = (left, right) if side == 'left' else (right, left)
            if matched >= 3 and (matched + 3) & (matched + 2) and fits(other, 4):
                pairs.append((donor, target))
    choices = [frozenset()]
    choices.extend(frozenset((target,)) for _, target in pairs)
    for (a, z), (b, w) in combinations(pairs, 2):
        if a != b and z != w and abs(z - w) != 1:
            choices.append(frozenset((z, w)))
    return choices


def capacity(width):
    free = set()
    for target in range(1, width):
        for donor in (1, 2):
            left = donor + target
            if fits(left, 4) and fits(3 + width - left, 4):
                free.add(target)
    return max(len(a | b | free)
               for a in placements(width, 'left')
               for b in placements(width, 'right') if a.isdisjoint(b))


if __name__ == '__main__':
    for width in range(3, 13):
        result = capacity(width)
        expected = 0 if width <= 4 else width - 3
        assert result == expected
        print(f'width={width} local_upper_bound={result}')
