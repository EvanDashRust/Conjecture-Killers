"""Exact sums and one real forbidden simultaneous choice for the small cyclic spin cases."""

def main():
    for k in range(5, 11):
        full = (1 << k)-1
        cases = missing = 0
        for c in range(1 << k):
            if (k+c.bit_count()) % 2:
                continue
            for q in range(2, k//2+1):
                permitted = [x for x in range(1 << k) if not (x & 1 and x >> q & 1)]
                lengths = {k + 2*x.bit_count() +
                           (c ^ x ^ (((x << 1) & full) | (x >> (k-1)))).bit_count()
                           for x in permitted}
                assert any(not (n & (n-1)) for n in lengths)
                vals = {(n-k-c.bit_count())//2 for n in lengths}
                holes = set(range(k-1))-vals
                assert holes == ({1} if not c else set())
                missing += len(holes)
                cases += 1
        print("k",k,"all even-baseline sign/chord cases up to rotation/reflection",
              cases,"missed dyadic cases",0,"low holes (all f=1, c=0)",missing)


if __name__ == "__main__":
    main()
