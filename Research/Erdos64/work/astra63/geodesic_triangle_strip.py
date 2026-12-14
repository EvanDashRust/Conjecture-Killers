"""Independent check after the one-hole triangle-strip classification."""
from collections import Counter
from itertools import permutations


def first_dyadic(adj):
    # Enumerate by the smallest cycle vertex. Both directions are harmless.
    for length in (4, 8, 16):
        if length > len(adj):
            continue
        for v in range(len(adj)):
            stack = [(v, 1 << v, 1)]
            while stack:
                x, used, count = stack.pop()
                if count == length:
                    if v in adj[x]:
                        return length
                    continue
                for y in adj[x]:
                    if y > v and not (used >> y) & 1:
                        stack.append((y, used | (1 << y), count + 1))
    return 0


def census(length):
    slots = range(1, length)
    rows = Counter()
    for j in range(1, length - 1):
        qslots = [z for z in slots if z != j and z != j + 1]
        for hole, fork in permutations(slots, 2):
            pslots = [z for z in slots if z != hole and z != fork]
            for targets in permutations(qslots):
                if any(abs(i - z) > 1 for i, z in zip(pslots, targets)):
                    continue
                # Allow even positions of the fork attachment that shorten
                # the spine. A dyadic in this larger class still suffices.
                adj = [set() for _ in range(2 * length + 1)]
                p = list(range(length + 1))
                q = [0, *range(length + 1, 2 * length), length]
                v = 2 * length

                def link(a, b):
                    adj[a].add(b)
                    adj[b].add(a)

                for rail in [p, q]:
                    for a, b in zip(rail, rail[1:]):
                        link(a, b)
                for a, b in zip(pslots, targets):
                    link(p[a], q[b])
                link(v, q[j])
                link(v, q[j + 1])
                link(v, p[fork])
                rows[first_dyadic(adj)] += 1
    return rows


if __name__ == '__main__':
    print('span first_C4 first_C8 first_C16 survivor')
    for length in range(3, 9):
        rows = census(length)
        print(length, *(rows[k] for k in [4, 8, 16, 0]))
