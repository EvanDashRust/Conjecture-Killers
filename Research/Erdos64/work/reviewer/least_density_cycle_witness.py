"""Enumerate allowable attachments of a high vertex to a cycle, and protected triple packings."""
from functools import lru_cache
from itertools import combinations


def check(s):
    forbidden = set()
    power = 4
    while power - 2 < s:
        forbidden.update((power - 2, s - (power - 2)))
        power *= 2
    pairs = [sum(1 << v for v in p) for p in combinations(range(s), 2)
             if p[1] - p[0] in forbidden]
    triples = [(sum(1 << ((i + j) % s) for j in (0, 1, 2)),
                (1 << i) | (1 << ((i + 2) % s))) for i in range(s)]
    @lru_cache(maxsize=None)
    def pack(left, witness):
        if not left:
            return (0, 0)
        site = left & -left
        value = pack(left ^ site, witness)
        for triple, ends in triples:
            if triple & site and triple & left == triple:
                p, b = pack(left ^ triple, witness)
                value = max(value, (1 + p, b - (ends & witness).bit_count()))
        return value
    worst_hits = 0
    worst = None
    for mask in range(1, 1 << s, 2):
        if mask.bit_count() < 2 or any(mask & p == p for p in pairs):
            continue
        p, minus_hits = pack((1 << s) - 1, mask)
        assert p == s // 3
        if -minus_hits > worst_hits:
            worst_hits, worst = -minus_hits, mask
    return worst_hits, ([] if worst is None else [i for i in range(s) if worst >> i & 1])


if __name__ == '__main__':
    import sys
    for s in map(int, sys.argv[1:]):
        print(s, s // 3, *check(s), flush=True)
