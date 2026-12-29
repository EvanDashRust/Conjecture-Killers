"""Independent finite arithmetic controls for section_prices.md."""
from itertools import product
from random import Random


def partition(items, limit):
    """Groups of consecutive indices, with oversize singletons isolated."""
    j = 0
    for i, a in enumerate(items):
        if i > j and sum(items[j:i]) + a > limit:
            yield tuple(range(j, i))
            j = i
    if j < len(items):
        yield tuple(range(j, len(items)))


def pieces():
    num = 0
    for size in range(1, 8):
        for seq in product((1, 2, 4, 7), repeat=size):
            for limit, g in ((2, 1), (4, 2), (6, 3), (9, 4)):
                parts = list(partition(seq, limit))
                assert sum(parts, ()) == tuple(range(size))
                advances = [sum(seq[i] for i in group) for group in parts]
                assert all(a + b > limit for a, b in zip(advances, advances[1:]))
                assert (len(parts)-1)*limit <= 2*sum(seq)
                chains = 0
                for group, total in zip(parts, advances):
                    if total > limit:
                        assert len(group) == 1
                        continue
                    for i in group:
                        if seq[i] <= g and (i == group[0] or seq[i-1] > g):
                            chains += 1
                assert chains <= len(parts) + sum(seq)//g
                num += 1
    return num


def forest():
    """Build price trees first, cut by raw maxima second."""
    rng = Random(3723951)
    nodes = 0
    for _ in range(2500):
        n = rng.randrange(1, 300)
        children = [[] for _ in range(n)]
        roots = [0]
        for i in range(1, n):
            if rng.randrange(9):
                children[rng.randrange(i)].append(i)
            else:
                roots.append(i)
        units = [rng.randrange(1, 26) for _ in range(n)]
        p = units.copy()
        for i in reversed(range(n)):
            p[i] += sum(p[j] for j in children[i])
        r = sum(p[i] for i in roots)
        assert r == sum(units)
        d = rng.randrange(20, 161)
        g = rng.randrange(1, d)
        heavy = {i for i in range(n) if p[i] > d}
        degree = {i: sum(j in heavy for j in children[i]) for i in heavy}
        tips = {i for i in heavy if not degree[i]}
        branch = {i for i in heavy if degree[i] >= 2}
        assert sum(p[i] for i in tips) <= r
        assert len(tips)*d <= r
        assert sum(degree[i] for i in branch) <= 2*len(tips)
        rest = {i for i in heavy if degree[i] == 1}
        chains = rest - {j for i in rest for j in children[i]}
        assert len(chains) <= 2*len(tips)
        init = sum(p[i] for i in roots if i not in heavy)
        advances = 0
        large = 0
        extra = 0
        for i in heavy:
            a = p[i] - sum(p[j] for j in children[i] if j in heavy)
            assert a == units[i] + sum(p[j] for j in children[i] if j not in heavy)
            if i in rest:
                advances += a
                large += a > g
                if a <= g:
                    assert all(p[j] <= g for j in children[i] if j not in heavy)
            else:
                extra += a
        assert large*g <= advances
        assert advances + extra + init == r
        nodes += n
    return nodes


def add(a, b):
    return {x + y for x in a for y in b}


def reserve():
    count = 0
    for k in (1, 2, 3, 4):
        moves = tuple((i, i+1) for i in range(1, 5))
        for chain in product(moves, repeat=k):
            sums = {0}
            for pair in chain:
                sums = add(sums, pair)
            assert len(sums) == k+1
            for bits in range(64):
                child = [1] + [i+2 for i in range(6) if bits >> i & 1] + [8]
                if max(b-a for a, b in zip(child, child[1:])) > k:
                    continue
                cycles = add(add(sums, child), {k})
                assert len(cycles) == max(cycles) - min(cycles) + 1
                excess = max(cycles) - 2*min(cycles)
                assert excess >= max(child)-2*min(child)-k-max(sums)
                if excess >= 0:
                    assert any(t & (t-1) == 0 for t in cycles if t >= 4)
                count += 1
    return count


if __name__ == "__main__":
    print("section and secondary partition arrays", pieces())
    print("raw nodes in sampled forests", forest())
    print("actual integer absorption arrays", reserve())
