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


if __name__ == "__main__":
    main()
