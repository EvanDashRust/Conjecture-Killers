"""2-SAT certificates for the exposed-pair test in chorded_exits.md.

All short patterns are actual simple paths in a polygon with one or
two crossing chords. The large-arc reduction is proved separately.
"""

from itertools import product
from collections import Counter, defaultdict


def canonical(g):
    return min(h[i:] + h[:i] for h in (g, g[::-1])
               for i in range(len(g)))


def model(gaps, bounded):
    n = sum(gaps)
    k = len(gaps) // 2
    chords = [sum(gaps[:i]) for i in range(2 * k)]
    ports = sorted(set(range(n)) - set(chords))
    label = {x: sum(a < x for a in chords) for x in ports}
    adj = [[(i - 1) % n, (i + 1) % n] for i in range(n)]
    for j in range(k):
        a, b = chords[j], chords[j + k]
        adj[a].append(b)
        adj[b].append(a)
    paths = defaultdict(set)
    for x in range(n):
        stack = [(x, 1 << x, 1)]
        while stack:
            u, mask, m = stack.pop()
            for v in adj[u]:
                if v == x and (m in (4, 8) or bounded and m == 16):
                    return None
                if mask >> v & 1 or (not bounded and m >= 8):
                    continue
                if x < v and x in label and v in label:
                    paths[x, v].add(m)
                stack.append((v, mask | (1 << v), m + 1))
    flags = []
    candidates = []
    for (x, y), costs in paths.items():
        if costs & ({2, 6, 14} if bounded else {2, 6}):
            flags.append((x, y))
        if not costs & {2, 6}:
            continue
        # On short single-chord cycles permit a four-against-four
        # difference of two also when both ends lie in the same gap.
        if bounded and k == 1:
            sums = set(map(sum, product(costs, repeat=4)))
            usable = bool(sums & {z + 2 for z in sums})
        else:
            usable = label[x] != label[y] or (k == 1 and 2 in gaps)
        if usable:
            candidates.append((x, y, max(costs) - 2 * min(costs)))
    return ports, flags, candidates


def impossible(data, margin):
    ports, flags, candidates = data
    ix = {x: 2 * i for i, x in enumerate(ports)}
    # even literal = available, odd = marked. No marked-marked flag.
    reach = [1 << i for i in range(2 * len(ports))]
    for x, y in flags:
        reach[ix[x] + 1] |= 1 << ix[y]
        reach[ix[y] + 1] |= 1 << ix[x]
    for x, y, signed in candidates:
        if margin is None or signed >= margin:
            reach[ix[x]] |= 1 << (ix[y] + 1)
            reach[ix[y]] |= 1 << (ix[x] + 1)
    for j in range(len(reach)):
        bit, row = 1 << j, reach[j]
        for i in range(len(reach)):
            if reach[i] & bit:
                reach[i] |= row
    return any((reach[i] >> (i + 1)) & (reach[i + 1] >> i) & 1
               for i in range(0, len(reach), 2))


def patterns(k, bounded):
    if bounded:
        def gen(prefix, s, left):
            if not left:
                if prefix == canonical(prefix):
                    yield prefix
                return
            for a in range(2, s - 2 * (left - 1) + 1):
                yield from gen(prefix + (a,), s - a, left - 1)
        yield from gen((), 31, 2 * k)
    else:
        for g in product(range(2, 18), repeat=2 * k):
            if g[0] == min(g) and g == canonical(g):
                if k == 1 and g[0] == 2 and g[1] >= 6:
                    continue  # direct odd-walk argument
                yield g


def run():
    for k in (1, 2):
        if k == 2:
            print()
        tallies = Counter()
        for g in patterns(k, False):
            spec = model(g, False)
            if spec is not None:
                assert impossible(spec, None), (k, g)
                tallies["tested"] += 1
            else:
                tallies["square or octagon"] += 1
        print("reduced", k, dict(tallies), flush=True)
        worst = defaultdict(list)
        for g in patterns(k, True):
            spec = model(g, True)
            if spec is not None:
                for d in (4, 3, 2, 1, 0, -1):
                    if impossible(spec, d):
                        worst[d].append(g)
                        break
                else:
                    raise AssertionError((k, g))
        print("complete through circumference 31, chords", k)
        for d in sorted(worst):
            print("  signed lower bound", d, "cases", len(worst[d]),
                  *([worst[d]] if d < 3 else []))
        if k == 2:
            assert min(worst) >= 3
        else:
            assert min(worst) == 0
            assert worst[0] == [(2, 4)] and worst[1] == [(4, 5), (4, 9)]
            assert not worst[2]


if __name__ == "__main__":
    run()
