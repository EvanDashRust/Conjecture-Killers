"""Independent finite elimination of d=4, b<=8 via the classified forest pieces."""

from collections import Counter


def check(b):
    # One feature is either a chord, or a whole off-path tree with its two sites.
    size = b + 1
    features = []
    for gap in (2, 4, 5):
        if gap - 1 <= b - 4:
            for i in range(b + 1 - gap):
                features.append(((i, i + gap),))
    for left, right in ((3, 3), (3, 4), (4, 3)):
        if left + right - 3 <= b - 4:
            for i in range(b + 1 - left - right):
                j, k = i + left, i + left + right
                u, v = size, size + 1
                size += 2
                features.append(((i,u), (j,u), (u,v), (j,v), (k,v)))

    base = [0] * size
    for i in range(b):
        base[i] |= 1 << (i + 1)
        base[i + 1] |= 1 << i
    covering = [0] * (b + 1)
    for h, edges in enumerate(features):
        for x, y in edges:
            for z in (x, y):
                if z <= b:
                    covering[z] |= 1 << h

    def bits(mask):
        while mask:
            bit = mask & -mask
            yield bit.bit_length() - 1
            mask ^= bit

    def any_path(adj, a, t, lengths):
        last = max(lengths)

        def visit(v, seen, length):
            if v == t:
                return length in lengths
            if length >= last:
                return False
            return any(visit(w, seen | (1 << w), length + 1)
                       for w in bits(adj[v] & ~seen))

        return visit(a, 1 << a, 0)

    def add(adj, h):
        next_adj = adj.copy()
        for a, z in features[h]:
            # A new 4-, 8-, or 16-cycle requires an old 3-, 7-, or 15-edge path.
            if any_path(next_adj, a, z, {3, 7, 15}):
                return None
            next_adj[a] |= 1 << z
            next_adj[z] |= 1 << a
        if next_adj[0].bit_count() > 2 or next_adj[b].bit_count() > 2:
            return None
        if any_path(next_adj, 0, b, set(range(4)) | set(range(b + 1, size))):
            return None
        return next_adj

    stats = Counter()
    seen_masks = set()
    covers = []

    def visit(adj, mask):
        if mask in seen_masks:
            return
        seen_masks.add(mask)
        need = [v for v in range(b + 1)
                if adj[v].bit_count() < (2 if v in (0, b) else 3)]
        if not need:
            covers.append(mask)
            return
        # For any feasible extension, some selected new edge covers this vertex.
        v = min(need, key=lambda z: (covering[z] & ~mask).bit_count())
        for h in bits(covering[v] & ~mask):
            stats['attempts'] += 1
            new = add(adj, h)
            if new is not None:
                visit(new, mask | (1 << h))

    visit(base, 0)
    print("b", b, "features", len(features), "partial states", len(seen_masks),
          "augmentations", stats['attempts'], "degree covers", len(covers))
    if covers:
        for mask in covers[:4]:
            print("  candidate", [features[i] for i in bits(mask)])
    return covers


if __name__ == '__main__':
    assert not any(check(maximum) for maximum in range(4, 9))
