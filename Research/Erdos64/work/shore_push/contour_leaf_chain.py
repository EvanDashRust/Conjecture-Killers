"""Enumerate attachment coordinates on consecutive degree-two tree sites."""

from collections.abc import Sequence


def compatible(coordinates: Sequence[int], candidate: int) -> bool:
    for index, coordinate in enumerate(coordinates):
        tree_gap = len(coordinates) - index
        rail_gap = abs(candidate - coordinate)
        if rail_gap == 0 or rail_gap > tree_gap + 2:
            return False
        cycle_length = tree_gap + rail_gap + 2
        if cycle_length & (cycle_length - 1) == 0:
            return False
    return True


states = [(0,)]
for run_length in range(2, 6):
    next_states = []
    # Orient the rail so that the first step is positive.
    increments = (2, 3) if run_length == 2 else (-3, -2, 2, 3)
    for coordinates in states:
        for increment in increments:
            candidate = coordinates[-1] + increment
            if compatible(coordinates, candidate):
                next_states.append((*coordinates, candidate))
    states = next_states
    print(f'{run_length} sites: {states}')

assert not states
