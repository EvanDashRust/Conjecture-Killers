"""Finite controls for weighted_marks.md. No formal certification."""

from heapq import heappop, heappush
from itertools import product
from random import Random

RNG = Random(6408192)


def charge():
    count = 0
    for mu in range(2, 100):
        for lost in range(mu + 1):
            for new in range(20):
                saved = 2 * ((mu - 1) - max(0, mu - lost + new - 1))
                assert saved >= lost - 2 * new
                count += 1
    return count


def connect(g, u, v):
    g.setdefault(u, set()).add(v)
    g.setdefault(v, set()).add(u)


def sep_instance():
    """Costs are integer multiples of 1/96."""
    g = {}
    terminals = {}
    costs = {}
    roots = []
    contacts = []
    columns = []
    n = 0
    for i in range(1, RNG.randint(3, 8)):
        col = []
        for j in range(17):
            row = list(range(n, n + RNG.randint(1, 3)))
            n += len(row)
            for x in row:
                g[x] = set()
                costs[x] = RNG.randint(4, 7)
                if j:
                    connect(g, x, RNG.choice(col[-1]))
                if len(row) > 1 and x != row[0]:
                    connect(g, row[0], x)
            col.append(row)
        roots.append(col[0][0])
        terminals[col[0][0]] = i
        contacts.append(col[-1])
        columns.append(col)
        # An ordinary terminal with the same name at low cost.
        connect(g, n, RNG.choice(col[1]))
        terminals[n] = i
        costs[n] = 4
        n += 1
    for i, col in enumerate(columns):
        connect(g, RNG.choice(col[16]), RNG.choice(contacts[i - 1]))
        # An extra name-0 terminal whose access has cost >1.
        z = RNG.choice(col[16])
        for _ in range(11):
            connect(g, z, n)
            costs[n] = RNG.randint(4, 7)
            z = n
            n += 1
        terminals[z] = 0
    return g, terminals, roots, costs


def shortest(g, terminals, costs, root, deleted=frozenset()):
    heap = [(costs[root], root)]
    best = {}
    while heap:
        dist, u = heappop(heap)
        if u in best or u in deleted:
            continue
        best[u] = dist
        if u in terminals and u != root:
            continue
        for v in g[u]:
            if v not in best:
                heappush(heap, (dist + costs[v], v))
    return best


def cover_test():
    nchecks = 0
    for _ in range(30):
        g, terminals, roots, costs = sep_instance()
        distances = {x: 10**9 for x in g}
        for root in roots:
            ds = shortest(g, terminals, costs, root)
            for x, val in ds.items():
                if x in terminals and terminals[x] != terminals[root]:
                    assert val >= 96
                distances[x] = min(distances[x], val)
        total = 0
        for r in range(13, 25):
            deleted = {
                x for x in g if x not in terminals and distances[x] - costs[x] < r <= distances[x]
            }
            total += len(deleted)
            for root in roots:
                reachable = shortest(g, terminals, costs, root, deleted)
                for end in reachable.keys() & terminals.keys():
                    assert terminals[root] == terminals[end]
                nchecks += 1
        assert total <= sum(costs.values())
    return nchecks


def matchings(tips):
    if not tips:
        yield []
        return
    for i in range(1, len(tips)):
        for rem in matchings(tips[1:i] + tips[i + 1 :]):
            yield [(tips[0], tips[i])] + rem


def marked_order():
    tested = 0
    for n in range(1, 7):
        for pairs in matchings(list(range(2 * n))):
            inc, dec = [], []
            for i, (_, y) in enumerate(pairs):
                inc.append(1 + max((inc[j] for j in range(i) if pairs[j][1] < y), default=0))
                dec.append(1 + max((dec[j] for j in range(i) if pairs[j][1] > y), default=0))
            assert n <= max(inc) * max(dec)
            for rank in range(1, max(inc) + 1):
                chain = [pairs[i] for i in range(n) if inc[i] == rank]
                coords = [x for x, _ in chain] + [y for _, y in reversed(chain)]
                assert coords == sorted(coords)
            for rank in range(1, max(dec) + 1):
                chain = [pairs[i] for i in range(n) if dec[i] == rank]
                groups = []
                for pair in chain:
                    if not groups or pair[0] > groups[-1][0][1]:
                        groups.append([])
                    groups[-1].append(pair)
                totals = []
                for parity in (0, 1):
                    start = -1
                    used = 0
                    for block in groups[parity::2]:
                        if len(block) % 2 == 0:
                            block = block[:-1]
                        assert block[0][0] > start
                        assert block[-1][0] < block[0][1]
                        start = block[-1][1]
                        used += len(block)
                    totals.append(used)
                assert 4 * max(totals) >= len(chain)
            tested += 1
    return tested


def arithmetic():
    for u in range(2, 500, 2):
        d, f = u**8, u**9
        assert f**3 * u**5 == d**4
        assert (1 + u**4) * u <= 2 * u**5
        assert 2 * f >= u**5 * (1 + u**4)
        assert (200 * u - 5) * d > 106 * f
    # Dual flow sampling, including target color zero.
    for names in range(2, 10):
        for i, j in product(range(names), repeat=2):
            if i == j:
                continue
            chosen = sum(b[i] == 1 and b[j] == 0 for b in product((0, 1), repeat=names))
            assert 4 * chosen == 2**names


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("repeat-charge ledgers", charge())
    print("source reachability after layer cuts", cover_test())
    print("ordered contact matchings", marked_order())
    arithmetic()
    print("cost exponents and color cuts OK")
