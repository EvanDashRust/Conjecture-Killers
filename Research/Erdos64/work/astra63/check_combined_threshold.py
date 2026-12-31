"""Integer controls for the combined-two-slot bound. Standard Python."""
from fractions import Fraction as F
from random import Random


def main():
    rng = Random(61549)
    tests = density = outside = 0
    for d in range(64, 6000):
        for den in (101, 127, 256, 511):
            delta = F(d, den)
            q0 = int(d+delta/2)
            J = 1 << (q0.bit_length()-1)
            assert J <= d+delta/2 < 2*J and J-delta <= d-delta/2
            p = J-delta
            for s in [0, F(d), J-delta/4, F(rng.randrange(d*8+1), 8)]:
                if s > d+delta/8:
                    continue
                t = J if s+delta/4 <= J else 2*J
                assert t >= 4 and t & (t-1) == 0
                a = t-s
                assert delta/4 <= a <= J+delta/4
                assert min(3*delta, a)-max(0, a-p) >= delta/4
                tests += 1
            for v in [delta, F(J), J+delta, 2*F(J)]:
                assert 0 <= (J if v <= J else 2*J)-v <= p
                outside += 1
            if d % 40 == 0:
                gaps = sum(not (delta <= v <= J or J+delta <= v <= 2*J)
                           for v in range(d+1))
                assert gaps <= 2*delta+2
                density += 1
    print('third price lower lengths', tests)
    print('outside closed boundaries', outside, 'full axis counts', density)


if __name__ == "__main__":
    main()
