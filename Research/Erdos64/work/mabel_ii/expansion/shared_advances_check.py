"""Run python -B shared_advances_check.py. Uses only the standard library."""

from itertools import combinations, product
from bisect import bisect_left
from random import Random

rng = Random(748398)


def verify_closed_costs():
    count = 0
    for Q in range(10, 65):
        D = 1 << (100*Q).bit_length()
        X = 13*Q
        for a, b, c in product((0, Q), repeat=3):
            positions = [X+12*Q+a, X+D+6*Q+b, X+2*D-2*Q+c]
            # All possible phases; costs matching the chosen parity.
            for phases in product((0, 1), repeat=3):
                caps = []
                for t, p in zip(positions, phases):
                    while True:
                        u = rng.randint(1, Q)
                        x = rng.randint(0, u)
                        connector = rng.randint(1, Q)
                        upper, lower = x+connector, u-x+connector
                        if max(upper, lower) <= Q and (upper+t) % 2 == p:
                            break
                    caps.append((upper, lower, u))
                i, j = next((i, j) for i, j in combinations(range(3), 2)
                            if phases[i] == phases[j])
                base = caps[i][1]+positions[j]-positions[i]-caps[i][2]+caps[j][0]
                loss = (j-i)*D-base
                assert loss % 2 == 0 and 3*Q <= loss <= 16*Q
                for ones in (0, 1, 40*Q, 80*Q-1, 80*Q):
                    assert 2*(ones//2 + 80*Q-ones) >= loss
                count += 1
    return count


def splits():
    cases = 0
    for Q in (10, 17, 30):
        # Deliberately leave most of the outer interval unmarked.
        x = [0]
        for _ in range(75000):
            x.append(x[-1]+rng.randrange(1, Q+1))
        end = x.pop()
        size = 1 << (end.bit_length()-1)
        for ofs in (0, 10000, 54800):
            marks = x[ofs:ofs+20000]
            X = 0 if bisect_left(marks, size) >= len(marks)//2 else end-size
            D = size//2
            while True:
                l, r, t = (bisect_left(marks, k) for k in (X, X+D, X+2*D))
                if min(r-l, t-r) >= 100*Q:
                    break
                if t-r > r-l:
                    X += D
                D //= 2
                assert D
            selected = [x[bisect_left(x, z)] for z in (X+12*Q, X+D+6*Q, X+2*D-2*Q)]
            for a, b in combinations(selected, 2):
                assert bisect_left(marks, b)-bisect_left(marks, a+1) >= 80*Q
            cases += 1
    return cases


if __name__ == "__main__":
    print("Phase placements with full edge costs", verify_closed_costs())
    print("Uneven critical bisections", splits())
