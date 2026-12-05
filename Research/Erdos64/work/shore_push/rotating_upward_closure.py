"""Exact complementary-side short routings for the rotating tree grammar."""

from rotating_transit_closure import MANY, glue, pack, reverse_split_sockets, run, tags


def upward():
    downward = {g: {(p, table) for _, p, _, table in values}
                for g, values in run(prune=True).items()}
    up = {g: set() for g in tags}
    # No real edges are outside the original full rooted display.
    up[None].add((0, pack({(): (0, MANY, True)})))
    seen = set()
    counts = []
    while True:
        updated = {g: set(up[g]) for g in tags}
        for a in tags:
            for b in tags:
                if a is not None and a == b:
                    continue
                for out in up[a]:
                    for other in downward[b]:
                        key = a, b, out, other
                        if key in seen:
                            continue
                        seen.add(key)
                        p, q = out[0], other[0]
                        variants = {other[1]}
                        if b is not None:
                            variants.add(reverse_split_sockets(other[1], b))
                        for sibling in variants:
                            new = glue(a, b, out[1], sibling, outside=1)
                            updated[b].add((p ^ q, new))
                            if b is not None:
                                updated[b].add((p ^ q, reverse_split_sockets(new, b)))
        counts.append([len(updated[g]) for g in tags])
        if updated == up:
            break
        up = updated
    print("upward fixed point rounds", counts)
    print("parent-context, sibling-profile checks", len(seen))
    for g in tags:
        worst = max(vals[parity] for parity, table in up[g] for _, vals in table if vals[2])
        print(f"boundary={g}, reverse profiles={len(up[g])}, max same-parity minimum={worst}")
        assert worst <= 4


if __name__ == "__main__":
    upward()
