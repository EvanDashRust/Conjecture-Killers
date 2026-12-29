"""Finite accounting controls for binary_minimum_frontier.md."""

from fractions import Fraction
from functools import cache
from itertools import product


# Rooted ordered binary controls with a choice ("pick") or a compatible fork.
@cache
def systems(n):
    if n == 0:
        return ((),)
    return tuple(
        (mode, a, b)
        for k in range(n)
        for a, b, mode in product(systems(k), systems(n - 1 - k), ("pick", "fork"))
    )


def selected(v):
    if not v or v[0] == "fork":
        return 0, v
    depth, endpoint = min((selected(c) for c in v[1:]), key=lambda pair: pair[0])
    return depth + 1, endpoint


def maximum_depth(v):
    if not v:
        return 0
    return max(selected(v)[0], *(maximum_depth(c) for c in v[1:]))


def check_one(v, budget):
    g = maximum_depth(v)
    working = [v]
    f = t = 0
    while len(working) <= budget:
        ready = [(i, selected(node)) for i, node in enumerate(working)]
        choices = [(i, job) for i, job in ready if job[1]]
        if not choices:
            break
        i, (steps, fork) = choices[-1]
        working[i : i + 1] = fork[1:]
        t += steps
        f += 1
        assert len(working) == 1 + f and t <= g * f and f <= budget
    overflow = len(working) > budget
    if not overflow:
        for node in working:
            steps, endpoint = selected(node)
            assert not endpoint
            f += 1
            t += steps
    assert f <= 2 * budget and t <= g * f
    return overflow


def trees():
    counts = [0, 0]
    for n in range(7):
        for v in systems(n):
            for j in range(1, 5):
                counts[int(check_one(v, j))] += 1
    print("contracted trees and budgets, exhausted then overflow", *counts)


def endpoint_loss(x):
    return (2**38) * x * (1 + x.bit_length())


def shell_arithmetic():
    cases = 0
    for r in range(64, 400, 7):
        B = 2**r
        L = r + 1
        T = B // (L * (2**55))
        if T < 1:
            continue
        assert 3000 * endpoint_loss(T) <= B
        J = T
        shells = 0
        reciprocal = Fraction(0)
        logs = 0
        while J < B**13:
            shells += 1
            reciprocal += Fraction(1, J)
            logs += 1 + (2 * J).bit_length()
            J *= 2
        assert shells <= 13 * L and reciprocal <= Fraction(2, T) and logs <= 200 * L**2
        cases += 1
    print("doubling and illustrative endpoint-loss checks", cases)


def activation_arithmetic():
    cases = 0
    for B in (10000, 15000, 20000):
        for w, t, e in product(range(0, 30, 3), range(0, 50, 5), range(0, 50, 4)):
            # An illustrative gamma=1/10, unit constant C0=2.
            p = (B - w + 1) // 2
            assert p > 10 * (w + 2 * t + 3 * e)
            cases += 1
    print("illustrative lower-end tests", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    trees()
    shell_arithmetic()
    activation_arithmetic()
