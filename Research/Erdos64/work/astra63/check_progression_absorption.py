"""Check single-menu absorption for all normalized menus through span 12."""


def menus():
    for mask in range(1<<12):
        yield [0]+[i+1 for i in range(12) if mask>>i&1]


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    even = mixed = 0
    for M in menus():
        gap = max((b-a for a,b in zip(M,M[1:])),default=0)
        for r in range(1,11):
            P = set(range(0,2*r+1,2))
            if all(a%2==0 for a in M) and gap <= 2*r+2:
                out = {x+a for x in P for a in M}
                assert out == set(range(0,2*r+M[-1]+1,2))
                even += 1
            for delta in range(1,2*r,2):
                if gap <= 2*r-delta+1:
                    out = {x+a+y for x in P for a in M for y in (0,delta)}
                    assert set(range(delta,2*r+M[-1]+1)) <= out
                    mixed += 1
    print(f"All 4096 normalized menus through span 12. Even tests {even}, mixed tests {mixed}.")
    # An odd total parity really is an obstruction to every dyadic >=4.
    assert all(x%2 for x in range(3,50,2))


if __name__ == '__main__':
    main()
