"""Symbolic finite check for all dyadic D>=64, E/D>=8 a power of two."""
from itertools import combinations, product

# A triple (a,b,c) denotes the physical arm length aE+bD+c.
SPECTRA = [
 [(0,1,-10),(0,1,0),(0,1,1),(0,1,2),(0,2,-4),(0,2,-1)],
 [(0,1,-9),(0,1,0),(0,1,2),(0,2,-5),(0,2,-2),(0,2,1)],
 [(1,0,-9),(1,0,-1),(1,0,0),(1,0,1),(1,0,2),(2,-3,6),
  (2,-2,3),(2,-2,4),(2,-1,-2),(2,-1,11),(2,-1,12),(2,-1,14),(2,0,-4),(2,0,8)],
 [(1,0,-9),(1,0,-1),(1,0,0),(1,0,1),(1,0,2),(2,-3,15),
  (2,-2,3),(2,-2,4),(2,-1,-14),(2,-1,8),(2,-1,9),(2,-1,11),
  (2,-1,12),(2,-1,14),(2,0,-5),(2,0,5)],
]


def all_sums(slots):
    return {tuple(map(sum,zip(*ts))) for ts in product(*(SPECTRA[i] for i in slots))}


def exact_power(a,b,c):
    return c==0 and ((a==0 and b in (1,2,4,8)) or (a in (1,2,4) and b==0))


def offsets(r):
    return ([(-r-t,) for t in range(r+1)]+[(1-r,)]+
            [tuple(range(lo-r-t,hi-r-t+1)) for t in range(r)
             for lo,hi in ((2,3),(4,7),(6,15))])


def main():
    for r in range(1,5):
        for slots in combinations(range(4),r):
            sa=all_sums(slots)
            for opts in offsets(r):
                assert any(exact_power(e,d,c+j) for e,d,c in sa for j in opts)
        print(f"Passed every order-{r} donor subset and all {len(offsets(r))} closing tests")
    for slots,turns in [((0,1),(4,5)),((2,3),(3,4,5)),((0,1,2,3),(5,6))]:
        for e,d,c in all_sums(slots):
            for j in turns:
                # Targets >=D; with any large-stage pair targets are >=E.
                assert abs(c+j)<64
                assert not e or abs(d)<8
                assert not exact_power(e,d,c+j)
    print("No straight cycle on the small, large, or combined stages at any scale")
    for i,row in enumerate(SPECTRA):
        sa=all_sums((i,i,i))
        failing=[opts for opts in offsets(3) if not any(exact_power(a,b,c+j)
                 for a,b,c in sa for j in opts)]
        assert failing
        for opts in failing:
            for a,b,c in sa:
                for j in opts:
                    assert abs(c+j)<64 and abs(b)<16
                    # At ratio >=16, any large cyclic target needs b=0.
                    # Ratio eight is the only additional divisibility case.
                    coefficient=8*a+b
                    assert c+j!=0 or coefficient<=0 or coefficient & (coefficient-1)
    print("Each donor fails a calibration on three copies of itself")


if __name__=="__main__":
    main()

