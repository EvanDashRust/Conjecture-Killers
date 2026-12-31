"""Finite controls on uncolored changes and prescribed start parities."""
from itertools import product


def starts(a, r):
    return {x for x in a if all(x+i in a for i in range(1, r+1))}


def main():
    trials = parities = 0
    samples = [{i for i in range(8) if mask >> i & 1}
               for mask in range(1, 256)]
    for r in range(1, 7):
        for choices in product([1, 2], repeat=2*r):
            go = {0}
            for step in choices:
                go |= {z+step for z in go}
            assert all(t in go for t in range(0, 2*r+1, 2))
            prices = samples[(sum(i*x for i, x in enumerate(choices))+r) % 255]
            combined = {x+y for x in prices for y in go}
            assert starts(prices, 1) <= starts(combined, 2*r+1)
            trials += 1
        for a in samples:
            for k in (0, 1):
                long = starts(a, r+1)
                specified = {x+((x-k) & 1) for x in long}
                assert all(x % 2 == k for x in specified)
                assert specified <= starts(a, r)
                assert 2*len(specified) >= len(long)
                parities += 1
    print("independent movement arrays", trials)
    print("parity tests", parities)


if __name__ == "__main__":
    main()
