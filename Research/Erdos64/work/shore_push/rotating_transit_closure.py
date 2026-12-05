"""All-height fixed-point check for local nearest-neighbor interchanges."""

from itertools import product
from rotating_level_transits import leaf, normalize, transitions


LIMIT = 7
MANY = LIMIT + 1
tags = (None, 0, 1, 2)


def pack(d):
    return tuple(sorted(d.items()))


def reverse_split_sockets(profile, split):
    def swap(foot):
        layer, arm = foot
        return (layer, arm ^ int(layer == split))

    return pack({normalize([tuple(swap(v) for v in pair) for pair in state]): value
                 for state, value in profile})


def glue(older, younger, left, right, top=False, outside=0):
    result = {}
    for (s, (ea, oa, full_a)), (t, (eb, ob, full_b)) in product(left, right):
        for u in transitions(older, younger, s, t, outside):
            if (u == "closed") != top:
                continue
            e, o, full = result.get(u, (MANY, MANY, False))
            result[u] = min(e, ea + eb, oa + ob), min(o, ea + ob, oa + eb), full or (full_a and full_b)
    return pack(result)


def run(prune=False):
    profiles = {g: set() for g in tags}
    profiles[None].add((1, 1, False, pack({
        s: (MANY if lo else 0, lo if lo else MANY, hi == 1) for s, (lo, hi) in leaf().items()})))
    if prune:
        profiles[None].add((0, 0, False, pack({(): (0, MANY, True)})))
    seen = set()
    counts = []
    while True:
        advance = {g: set(profiles[g]) for g in tags}
        for younger in tags:
            for lprof, rprof in product(profiles[younger], repeat=2):
                if (younger, lprof, rprof) in seen:
                    continue
                seen.add((younger, lprof, rprof))
                cnt = min(2, lprof[0] + rprof[0])
                parity = lprof[1] ^ rprof[1]
                left, right = lprof[3], rprof[3]
                inherited = (not lprof[0] and rprof[2]) or (not rprof[0] and lprof[2])
                # The two genuine non-base quartets differ by flipping the
                # order of the right child's duplicate sockets.
                variants = {right, reverse_split_sockets(right, younger)} if younger is not None else {right}
                for right_variant in variants:
                    root = dict(glue(None, younger, left, right_variant, top=True))
                    assert cnt < 2 or inherited or root.get("closed", (0, 0, False))[2], (
                        "nonspanning root", younger, lprof, rprof)
                    for older in tags:
                        if older is not None and older == younger:
                            continue
                        p = glue(older, younger, left, right_variant)
                        closed = dict(glue(older, younger, left, right_variant, top=True))
                        has_closed = bool(inherited or closed.get("closed", (0, 0, False))[2])
                        advance[older].add((cnt, parity, has_closed, p))
        sizes = [len(advance[g]) for g in tags]
        counts.append(sizes)
        if advance == profiles:
            break
        profiles = advance
    print("fixed point rounds, columns ordinary boundary and three split layers", counts)
    print("ordered child-profile pairs", len(seen))
    for g in tags:
        assert all(vals[parity] <= 4 for _, parity, _, p in profiles[g]
                   for _, vals in p if vals[2])
        print(f"boundary={g}, profiles={len(profiles[g])}, "
              f"max_full_state_minimum={max(min(e, o) for _, _, _, p in profiles[g] for _, (e, o, f) in p if f)}, "
              f"max_full_state_minimum_of_same_parity={max(vals[parity] for _, parity, _, p in profiles[g] for _, vals in p if vals[2])}")
    return profiles


if __name__ == "__main__":
    import sys
    run("--prune" in sys.argv)
