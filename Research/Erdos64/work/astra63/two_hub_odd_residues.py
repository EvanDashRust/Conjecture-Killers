"""Turn residue test for two_hub_odd_blocks.md. Python 3.10+, stdlib.

The sets on the two sides are coupled by the SAME arm at any one corner.
This script tests a necessary condition for a miss, allowing arbitrary
integer prices independently between corners. No random or SAT input.
"""


def powers(h):
    return {pow(2,i,h) for i in range(1,h+1)}


def missed(h, dvals):
    """Return the set of possible d modulo h under a missed target."""
    E = powers(h)
    # Both sides admit two consecutive residues at an antipodal corner.
    if all(any((x+j)%h in E for j in (0,1,2)) for x in range(h)):
        print("gain",h,"all triples hit")
        return set()

    full = (1<<h)-1
    def shift(bits,r):
        r = r%h
        return ((bits<<r)|(bits>>(h-r))) & full

    def basis(bits):
        if bits.bit_count()*(bits.bit_count()-1) < h-1:
            return False
        w = 0
        vals = bits
        while vals:
            b = vals & -vals
            vals ^= b
            w |= shift(bits,1-b.bit_length())
        return w == full

    targets = sum(1<<i for i in E)
    seen = 0
    bad = set()

    def extend(A,B,free):
        nonlocal seen
        if not basis(B) or not basis(A|free):
            return
        if basis(A):
            seen += 1
            for d in dvals:
                for u in range(h):
                    # For each t a common c must give
                    # c +/- (t-d) in A and c-u +/- t in B.
                    if all(shift(A,t-d) & shift(A,d-t) &
                           shift(B,u+t) & shift(B,u-t) for t in range(h)):
                        bad.add(d)
                        break
        # Supersets of a basis must also be tested.
        while free:
            b = free & -free
            free ^= b
            extend(A|b,B & ~shift(targets,1-b.bit_length()),free)

    extend(1,full^targets,full^1)
    print("gain",h,"basis pairs",seen,"possible exceptional shifts",sorted(bad))
    return bad


def run():
    if not __debug__:
        raise SystemExit("Use assertions")
    for h in range(1,30,2):
        possible = {d%h for d in range(1,(31-h)//2+1)}
        bad = missed(h,range(h))
        assert not (possible & bad), (h,possible&bad)


if __name__ == "__main__":
    run()
