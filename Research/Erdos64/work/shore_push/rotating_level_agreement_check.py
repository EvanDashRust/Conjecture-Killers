"""Finite physical and split checks for RotatingLevelAgreementBarrier.md."""

from random import Random


def address(label, height, layer):
    bits = list(f"{label:0{height}b}")
    for depth in range(1, height):
        if depth % 3 == layer:
            bits[depth - 1], bits[depth] = bits[depth], bits[depth - 1]
    return "".join(bits)


def clades(height):
    # Each tree node is its literal root-to-node binary address.
    layers = []
    for layer in range(3):
        at = {}
        for label in range(2**height):
            code = address(label, height, layer)
            for depth in range(1, height + 1):
                at.setdefault(code[:depth], []).append(label)
        layers.append([sum(1 << v for v in labels) for labels in at.values()])
    return layers


def common(layers, sample):
    full = sum(1 << v for v in sample)
    shared = None
    for layer in layers:
        cuts = set()
        for clade in layer:
            one = full & clade
            other = full ^ one
            if one and other:
                cuts.add(min(one, other))
        shared = cuts if shared is None else shared & cuts
    return max(min(side.bit_count(), (full ^ side).bit_count()) for side in shared)


def square_of_cherries(height):
    first, second = 0, 1
    retaining = [k for k in range(3) if k != (height - 1) % 3]
    cycle = []
    for k, pair in zip(retaining, ((first, second), (second, first))):
        u, v = [address(label, height, k) for label in pair]
        assert u[:-1] == v[:-1]
        cycle.extend([("center", pair[0]), (k, u), (k, u[:-1]), (k, v)])
    assert len(cycle) == len(set(cycle)) == 8
    for a, b in zip(cycle, cycle[1:] + cycle[:1]):
        if a[0] == "center" or b[0] == "center":
            star, tip = (a, b) if a[0] == "center" else (b, a)
            assert tip[1] == address(star[1], height, tip[0])
        else:
            u, v = sorted((a[1], b[1]), key=len)
            assert a[0] == b[0] and v[:-1] == u and len(v) == height
    return cycle


def verify():
    rng = Random(64)
    for height in range(4, 9):
        layers = clades(height)
        assert common(layers, range(2**height)) == 1
        square_of_cherries(height)
        tests = 0
        for m in (3, 4):
            outer_depth = height - m - 1
            if outer_depth < 0:
                continue
            for base in sorted({0, 2**height - 2**(m + 1)}):
                choices = range(2 ** (2**m)) if m == 3 else [
                    rng.getrandbits(2**m) for _ in range(256)
                ]
                for choice in choices:
                    sample = [base + 2 * c + (choice >> c & 1) for c in range(2**m)]
                    assert common(layers, sample) <= 2
                    tests += 1
        print(f"height={height}, labels={2**height}, representative tests={tests}, "
              "full common nontrivial splits=0, physical C8 verified")


if __name__ == "__main__":
    verify()
