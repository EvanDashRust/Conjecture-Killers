"""Finite integer controls for rail_logarithmic.md, no graph search."""


def has_power(lo, hi):
    assert lo > 0
    return (1 << ((lo - 1).bit_length())) <= hi


def verify_band(R, a, b):
    w = b - a
    u = 1 if w % 2 else 2
    v = (w - u) // 2
    assert u + 2 * v == w and u in (1, 2) and v >= 0
    base = 2 * u + v + (u + v + 1)
    padding = 2 * a - R // 2 - base
    assert padding >= 0
    assert base + padding + 2 * w == 2 * b - R // 2
    if R <= 4096:
        attained = {base + padding + 2 * i + 4 * j
                    for i in range(u + 1) for j in range(v + 1)}
        assert attained == set(range(2 * a - R // 2, 2 * b - R // 2 + 1, 2))


def verify_levels(n):
    cross_intervals = 0
    menus = []
    for j in range(1, n + 1):
        R = 2 ** (4*j + 4)
        (a,b), (c,d) = menu = ((R//2+1,7*R//8-1), (R,3*R//2))
        assert b-a+1+d-c+1 == 7*R//8
        assert not has_power(a+c-R//2,b+d-R//2)
        for lower, upper in menu:
            verify_band(R,lower,upper)
        if R <= 65536:
            occupied = 0
            for t in range(1,d+1):
                x=d-t+1
                occupied += (a<=x<=b or c<=x<=d)
                assert 2*occupied>t
        for i, old in enumerate(menus,1):
            for e,f in old:
                for g,h in menu:
                    assert not has_power(e+g+j-i,f+h+j-i)
                    cross_intervals+=1
        menus.append(menu)
    print(f"verified {n} rungs, {cross_intervals} inter-rung sum intervals")
    print("checked all endpoint tails through R=65536 and hexagon grids through R=4096")


if __name__ == "__main__":
    verify_levels(64)
