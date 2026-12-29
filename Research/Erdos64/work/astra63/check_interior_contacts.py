"""Finite controls for InteriorContacts.md and RungMatrix.md. Standard library."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


def connected(pairs, n):
    par = list(range(n))

    def root(i):
        while par[i] != i:
            i = par[i]
        return i

    for a, b in pairs:
        par[root(a)] = root(b)
    return len({root(i) for i in range(n)}) == 1


def step(n):
    return [(i, (i+1) % n) for i in range(1, n, 2)]


def matchings(items):
    if not items:
        yield []
        return
    for j in range(1, len(items)):
        for rest in matchings(items[1:j] + items[j+1:]):
            yield [(items[0], items[j])] + rest


def local():
    options = [[(int(x[0])-1, int(x[1])-1) for x in row.split()]
               for row in ('15 36 24', '12 34 56', '12 45 36', '34 15 26')]
    counts = Counter(sum(connected(m + q, 6) for q in options)
                     for m in matchings(list(range(6))))
    assert counts[0] == 0 and sum(counts.values()) == 15
    print("six ports, available reconnections:", dict(sorted(counts.items())))
    bottom = [(0,2), (4,6), (1,7), (3,5)]
    assert not connected(step(8) + bottom, 8)
    assert connected([(i % 2, j % 2) for i, j in step(8)], 2)
    print("fixed bottom pairing can split a connected retained graph: verified")


def words():
    total = failure = 0
    for n in range(1, 5):
        for seq in product(range(3), repeat=2*n):
            if any(k % 2 for k in Counter(seq).values()):
                continue
            total += 1
            labels = sorted(set(seq))
            edges = [(labels.index(seq[i]), labels.index(seq[j])) for i, j in step(len(seq))]
            if connected(edges, len(labels)):
                continue
            failure += 1
            for subset in range(1, (1 << len(labels))-1):
                bit = [(subset >> j) & 1 for j in range(len(labels))]
                if any(bit[i] != bit[j] for i, j in edges):
                    continue
                changes = []
                for i in range(0, 2*n, 2):
                    x, y = bit[labels.index(seq[i])], bit[labels.index(seq[i+1])]
                    if x != y:
                        changes.append(x)
                assert changes and all(x != changes[i-1] for i, x in enumerate(changes))
    assert failure > 0
    print("no fixed occurrences, even words and failures with alternating cut:", total, failure)


def cert(rows):
    names = set().union(*map(set, rows))
    inside = set().union(*(set(row[1:-1]) for row in rows))
    missing = names - inside
    if not missing:
        return 1
    if len(rows) >= 2 and any(missing <= {row[0], rows[i-1][-1]}
                              for i, row in enumerate(rows)):
        return 2
    return 0


def lifted(rows):
    pos = defaultdict(list)
    for i, row in enumerate(rows):
        for j, name in enumerate(row):
            pos[name].append((i, j))
    options = [list(combinations(v, 2)) + [()] for v in pos.values() if len(v) >= 2]
    for selection in product(*options):
        use = [pair for pair in selection if pair]
        if not use:
            continue
        used = sorted(tip for pair in use for tip in pair)
        if any(k % 2 for k in Counter(i for i, j in used).values()):
            continue
        turn = [(used.index(a), used.index(b)) for a, b in use]
        if connected(turn + step(len(used)), len(used)):
            return True
    return False


def interior(rng):
    coverage = Counter()
    for rows in product(permutations(range(4), 3), repeat=3):
        criterion = cert(rows)
        coverage[criterion] += 1
        if criterion:
            assert lifted(rows)
    print("all 3 by 3 ordered contact lists on four names by test:", dict(coverage))
    coverage.clear()
    for _ in range(2200):
        p = rng.randrange(5, 10)
        rows = [rng.sample(range(p), rng.randrange(3, 6)) for _ in range(rng.randrange(2, 6))]
        criterion = cert(rows)
        coverage[criterion] += 1
        if criterion:
            assert lifted(rows)
    print("random ordered instances by test:", dict(coverage))


def polynomial(rng):
    trials = 0
    for k in range(2, 6):
        n = 2*k
        fixed = [(i, i+1) for i in range(0, n, 2)]
        tours = [m for m in matchings(list(range(n))) if connected(m + fixed, n)]
        for _ in range(200):
            W = [rng.randrange(1 << (k-1)) for _ in range(n)]
            terms = sum(all((W[a] & W[b]).bit_count() % 2 for a, b in m) for m in tours)
            assert terms % 2 == 0
            trials += 1
    print("binary terminal polynomial cancellations:", trials)


def rank(vectors):
    basis = {}
    for row in vectors:
        while row:
            k = row.bit_length()
            if k not in basis:
                basis[k] = row
                break
            row ^= basis[k]
    return len(basis)


def matrix(order):
    A = []
    for i, x in enumerate(order):
        row = sum(1 << j for j, y in enumerate(order) if (x-y)*(i-j) < 0)
        if row.bit_count() % 2 == 0:
            row |= 1 << i
        A.append(row)
    return A


def rails():
    for n in (2,4,6,8):
        counts = Counter()
        for order in permutations(range(n)):
            H = matrix(order)
            ok = rank(H) == n
            circuit = connected(list(zip(order[::2], order[1::2])) + step(n), n)
            counts[(int(ok), int(circuit))] += 1
            assert not ok or circuit
            bins = defaultdict(list)
            for tip, row in zip(order, H):
                bins[row].append(tip)
            paired = {tip for vals in bins.values() for tip in vals[:len(vals)//2*2]}
            sub = [tip for tip in order if tip in paired]
            assert rank(matrix(sub)) == len(sub) >= n - 12*rank(H) - 2
        print("rungs, (invertible, one circuit) counts:", n, dict(sorted(counts.items())))


if __name__ == '__main__':
    rng = Random(649102)
    local()
    words()
    interior(rng)
    polynomial(rng)
    rails()
