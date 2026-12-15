"""Independent finite residue checks for equal_power_hub_density.md."""


def rotate(bits, jump, n):
    jump %= n
    return ((bits << jump) | (bits >> (n - jump))) & ((1 << n) - 1)


def accepts(bits, n, shifts):
    supported = 0
    for k in shifts:
        supported |= bits & rotate(bits, k, n) & rotate(bits, -k, n)
    return supported == bits


def find_cyclic_mask(p, shifts):
    half = (1 << (2 * p)) - 1
    for low in range(half + 1):
        bits = low | ((low ^ half) << (2 * p))
        if accepts(bits, 4 * p, shifts):
            return bits
    return None


def main():
    for p in (1, 2, 4):
        assert find_cyclic_mask(p, range(1, 2 * p, 2)) is None
        print(f"p={p}: all {1 << (2*p)} anti-periodic half-sets tested; "
              "none permits an odd symmetric displacement at every served site")
    for p in (2, 4, 8):
        assert find_cyclic_mask(p, (-1, p - 1, -p - 1)) is None
        print(f"p={p}: no half-set permits all the q>=p comparison choices")

    p = 8
    n = 4 * p
    sites = {5, 6, 16, 17, 18, 19, 20, 23, 24, 25, 26, 27, 28, 29, 30, 31}
    assert {(i + 2 * p) % n for i in sites} == set(range(n)) - sites
    menus = {}
    for i in sites:
        c = next(c for c in range(160, 192)
                 if all((i + d) % n in sites
                        for d in (-c, c, -c - 1, c + 1)))
        menus[i] = [p, p + c, p + c + 1]
        assert all(length & (length - 1) for length in (14+c, 15+c, 13+2*c))
    left = {(i - a) % n for i in sites for a in menus[i]}
    right = {(i + a) % n for i in sites for a in menus[i]}
    assert not left.intersection(right)
    print("p=8 scaffold: 16/32 positions served with real menus "
          "8, 8+c, 9+c; all arm cycles and two-arm dyadic residues excluded")

    right = {0, 1, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 23, 26, 27, 30}
    mixed = {
        0: (8, 65), 1: (8, 9), 3: (4, 33), 4: (8, 33),
        5: (8, 9), 6: (4, 17), 7: (4, 33), 10: (4, 17),
        19: (4, 17), 22: (4, 33), 23: (4, 17), 24: (8, 9),
        25: (8, 65), 26: (4, 65), 28: (8, 9), 29: (8, 33),
    }
    mixed_menus = {}
    for i, (a, b) in mixed.items():
        assert a in {4, 8} and (b-1) & (b-2) == 0
        def valid(c):
            return (i+c) % 32 in right and (i-c) % 32 not in right
        c = next(c for c in range(384, 416) if valid(c) and valid(c+1))
        mixed_menus[i] = (a, b, c, c+1)
        assert all(valid(k) for k in mixed_menus[i])
        internal = {a+b-4, a+c-4, a+c-3, b+c-8, b+c-7, 2*c-11}
        assert all(k >= 3 and k & (k-1) for k in internal)
    for i, left_menu in mixed_menus.items():
        for j, right_menu in mixed_menus.items():
            distance = (j-i) % 32 or 32
            for a in left_menu:
                for b in right_menu:
                    cost = a+b+distance
                    assert cost % 32 and (cost >= 32 or cost & (cost-1))
    print("Mixed powers 4 and 8: 16/32 positions, two-leaf physical arms, "
          "each has a q+1 price and consecutive prices; all cycles excluded")


if __name__ == "__main__":
    main()
