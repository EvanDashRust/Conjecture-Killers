"""Run python -B shared_rigid_marks_check.py. No third-party requirements."""

from itertools import product, combinations


def jump_test(k, i, j, start_side, end_side, mode_a, mode_b):
    # A side has an optional intermediate vertex in each gap.
    def tip(rank, side):
        return rank, side

    def partial(rank, side, mode):
        if mode == 1:
            return "rung", rank
        if mode == 2:
            return "gap", rank, side
        return tip(rank, side)

    if mode_a == 1 and i == 0 or i == k+1 and mode_a == 2:
        return False
    if mode_b != 0 and j == k+1:
        return False
    upper = min(j+1, k+1)
    first = [tip(i, start_side)]
    start = partial(i, start_side, mode_a)
    if first[-1] != start:
        first.append(start)
    first.append(partial(j, end_side, mode_b))
    if mode_b == 1:
        first.append(tip(j, end_side))
    if upper != j:
        first.append(tip(upper, end_side))
    # We use unit side segments except where a step end is in a side gap.
    second = [tip(i, 1-start_side)]
    side = 1-start_side
    last = j-1
    if (side ^ ((j-i-1) % 2)) != 1-end_side:
        last -= 1
    for rank in range(i+1, upper+1):
        second.append(tip(rank, side))
        if rank <= last:
            second.append(("rung", rank))
            side ^= 1
            second.append(tip(rank, side))
    assert side == 1-end_side
    assert last-i >= j-i-2
    walk = first+list(reversed(second))
    # Both joining caps use the true boundary tips in this local test.
    assert len(walk) == len(set(walk))
    assert {walk[0], walk[-1]} == {tip(i, 0), tip(i, 1)}
    assert {first[-1], second[-1]} == {tip(upper, 0), tip(upper, 1)}
    return True


def joins():
    count = 0
    for k in range(6, 23):
        for i, j in combinations(range(k+2), 2):
            if j-i < 6:
                continue
            for s, t, a, b in product(range(2), range(2), range(3), range(3)):
                count += jump_test(k, i, j, s, t, a, b)
    return count


def spacing():
    tests = 0
    for marks in product(range(1, 6), repeat=5):
        x = [100*i for i in range(5)]
        y = [2000-100*i for i in range(5)]
        for prices in (
                [y[i]-x[i]-marks[i] for i in range(5)],
                [x[i]-x[0]+y[0]-y[i]-marks[0]-marks[i] for i in range(1, 5)],
                [x[i]-x[0]+x[i]-x[0]-marks[0]-marks[i] for i in range(1, 5)]):
            assert min(abs(a-b) for a, b in combinations(prices, 2)) >= 190
            tests += 1
    return tests


if __name__ == "__main__":
    print("Two-track jumps including prescribed end ranks", joins())
    print("Spaced prices on nested and reversed selections", spacing())
