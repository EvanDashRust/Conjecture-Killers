"""A four-donor abstract obstruction for straight cycles with one/two turns."""
from itertools import product

D = 256
P = {D-5, D-2, 2*D, 2*D+1, 2*D+2} | set(range(4*D//3-7,4*D//3+8))


def powers_hit(values, shifts):
    return sorted({i+j for i,j in product(values,shifts)
                   if i+j >= 4 and (i+j) & (i+j-1) == 0})


def main():
    sums = {0}
    for r in range(1,5):
        sums = {s+p for s,p in product(sums,P)}
        if r in (2,4):
            for t in (1,2):
                assert not powers_hit(sums,[t])
        # One physical arm is raw+2. A ring on r donors has base r joins.
        shifts = [(-r-s,) for s in range(r+1)] + [(1-r,)]
        for s in range(r):
            for a,b in ((2,3),(4,7),(6,15)):
                shifts.append(range(a-r-s,b-r-s+1))
        assert all(powers_hit(sums,cost) for cost in shifts)
        print(f"r={r}: all {len(shifts)} translated ring comparisons hit a dyadic")
    print("Two- and four-arm sums with one or two exterior turns all avoid dyadics")


if __name__ == "__main__":
    main()
