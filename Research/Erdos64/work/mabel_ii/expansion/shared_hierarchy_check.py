"""Run python -B shared_hierarchy_check.py. Uses only the standard library."""
from math import log
from random import Random
from fractions import Fraction

rng = Random(799531)


def check_gaps():
    failures = steps = 0
    for R in range(10, 151, 5):
        for _ in range(5):
            budget, prefix = 0, 0
            records = []
            last_direct = False
            for _ in range(250):
                if rng.randrange(6) == 0:
                    q = rng.randrange(1, 40)
                    advance = rng.randrange(1, R*q+1)
                    budget += q
                    prefix += advance
                    last_direct = False
                    continue
                direct = not last_direct and rng.randrange(2)
                last_direct = direct
                if not direct and budget >= 4*R+20:
                    offset = rng.randrange(1, R+1)
                    records.append((budget, prefix, prefix+offset))
                prefix += 2
            charged = 0
            for (t, B, start), (s, C, end) in zip(records, records[1:]):
                steps += 1
                assert C-B <= 4+(R+2)*(s-t)
                if 2*(C-B) <= t:
                    assert end <= start+t+1 and start <= end+s+1
                    continue
                rate = 1+Fraction(1, 4*(R+2))
                assert s >= t*rate
                charged += 1
            assert charged <= 8*(R+2)*log(2+budget)
            failures += charged
    return steps, failures


def choices():
    tested = 0
    for _ in range(2000):
        sums = {0, 1}
        claimed = 1
        for _ in range(rng.randrange(1, 16)):
            l = rng.randrange(1, 12)
            q = max(1, l-1)
            raised = [rng.choice((1, 2))] if l == 1 else [1]*q
            for d in raised:
                sums |= {x+d for x in sums}
            claimed += q
            assert set(range(claimed+1)) <= sums
            tested += 1
    return tested


if __name__ == "__main__":
    print("Consecutive nonunit pairs and paid gaps", check_gaps())
    print("Partial chain width increments", choices())
