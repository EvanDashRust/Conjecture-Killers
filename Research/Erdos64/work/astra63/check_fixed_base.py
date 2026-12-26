"""Finite checks for label_tiers.md and fixed_base.md.

Enumerate simple graphs, terminals and added deletions on five vertices.
Cores use literal terminal paths, independently of the joint assertions.
Test further deletions explicitly in every case with a nontrivial group.
"""
from collections import Counter
from itertools import combinations


def bits(s):
    while s:
        b = s & -s
        yield b.bit_length()-1
        s ^= b


def neighbors(g, u):
    out = 0
    for v in bits(u):
        out |= g[v]
    return out & ~u


def reach(g, seeds, usable):
    seen = seeds & usable
    while True:
        extra = neighbors(g, seen) & usable
        if not extra:
            return seen
        seen |= extra


def components(g, allowed):
    while allowed:
        part = reach(g, allowed & -allowed, allowed)
        yield part
        allowed ^= part


def core(g, allowed, terminals):
    terminals &= allowed
    out = terminals
    for start in bits(terminals):
        stack = [(start, 1 << start)]
        while stack:
            v, used = stack.pop()
            if v != start and terminals >> v & 1:
                out |= used
                continue
            for j in bits(g[v] & allowed & ~used):
                stack.append((j, used | (1 << j)))
    return out


def submasks(a):
    v = a
    while True:
        yield v
        if not v:
            return
        v = (v-1) & a


def verify(g, universe, terminal, big, q, small, stats):
    # The graph has already lost the reference cut. Now delete q too.
    stats['pairs'] += 1
    assert small & ~big == 0
    territory = {v: 1 << v for v in bits(small)}
    owner = {}
    for part in components(g, universe & ~q & ~small):
        pins = neighbors(g, part) & small
        assert pins.bit_count() <= 1
        if not pins:
            continue
        v = pins.bit_length()-1
        territory[v] |= part & big
        if part & big:
            stats['attached'] += 1
        for k in bits(part & big):
            owner[k] = v
        assert reach(g, pins, pins | (part & big)) == pins | (part & big)
        assert not (part & terminal)
        for frag in components(g, part):
            if not (neighbors(g, frag) & q):
                assert not (frag & big)
    merged = sum(territory.values())
    for a in bits(small):
        for b in bits(small & ~(1 << a)):
            assert not (neighbors(g, territory[a] ^ (1 << a)) & territory[b])
        assert not (neighbors(g, territory[a]) & big & ~(small | q))
        assert all(owner[k] == a for k in bits(territory[a] ^ (1 << a)))
    exceptions = set()
    for hanging in components(g, universe & ~big):
        pins = neighbors(g, hanging) & big
        assert pins.bit_count() <= 1
        if not (pins & merged):
            continue
        root = pins.bit_length()-1
        if hanging & q:
            exceptions.add(owner.get(root, root))
        else:
            assert not hanging & small
            attached = owner.get(root, root)
            assert reach(g, 1 << attached,
                         territory[attached] | hanging) & hanging == hanging
    assert len(exceptions) <= q.bit_count()
    stats['exceptions'] += len(exceptions)
    # The consequence for all simultaneous deletions follows already
    # by projecting every point hit in a group to that group's anchor.
    if small and (merged != small or len(g) < 5):
        for hit in submasks(big):
            projected = sum(1 << a for a in bits(small) if territory[a] & hit)
            assert projected.bit_count() <= hit.bit_count()
            keep = reach(g, terminal, small & ~projected)
            lifted = sum(territory[t] for t in bits(keep))
            assert not lifted & hit
            assert lifted & ~reach(g, terminal, big & ~hit) == 0
            stats['deletions'] += 1


def run(n):
    allv = (1 << n)-1
    pairs = list(combinations(range(n), 2))
    counts = Counter()
    for code in range(1 << len(pairs)):
        g = [0]*n
        for e in bits(code):
            u, v = pairs[e]
            g[u] |= 1 << v
            g[v] |= 1 << u
        values = {}
        for t in range(1, allv+1):
            big = core(g, allv, t)
            for q in range(1, allv+1):
                if (t & ~q).bit_count() == 0:
                    continue
                key = q, t & ~q
                if key not in values:
                    values[key] = core(g, allv & ~q, t)
                verify(g, allv, t, big, q, values[key], counts)
    print('order', n, 'graphs', 1 << len(pairs), dict(sorted(counts.items())))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for n in range(2, 6):
        run(n)
    print('PASS. Finite core and projection logic only.')
