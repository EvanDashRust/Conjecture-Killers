"""True contact menus of the isolated cells and tests after removing arm sites."""
from itertools import combinations, product
from collections import Counter
import networkx as nx

count = Counter()
powers = {4, 8, 16, 32, 64}


def cell(tips):
    g = nx.Graph()
    nx.add_cycle(g, "vpwcb")
    if "u" in tips:
        g.add_edges_from(["up", "uw"])
    if "z" in tips:
        g.add_edges_from(["zc", "zw"])
    return g


def menu(g, x, y):
    return {len(v)-1 for v in nx.all_simple_paths(g, x, y)}


base = {}
for tips in ("", "u", "z"):
    g = cell(tips)
    for x in "pcw"+tips:
        legs = [{d+1 for d in menu(g, x, y)} for y in "vb"]
        if x not in base:
            base[x] = legs
        else:
            assert all(a <= b for a, b in zip(base[x], legs))
    h = g.copy()
    h.remove_nodes_from("vb")
    assert min(menu(h, "p", "c")) == 2
    for x, y in combinations(set(g)-set("b" if tips == "u" else "v" if tips else "bv"), 2):
        assert min(menu(g, x, y)) <= 2 and max(menu(g, x, y)) <= 5
        count['turns'] += 1


def pair(x, y, reserve):
    return {p+q+t for i, a in enumerate(base[x]) for j, b in enumerate(base[y])
            for p in a for q in b for t in ([0] if i == j else reserve)}


for reserve in ([3, 6], [3, 6, 7]):
    admissible = set()
    for x, y in product(base, repeat=2):
        ext = pair(x, y, reserve)
        for d in range(1, 11):
            if not ({d+e for e in ext} & powers):
                admissible.add((x+y, d))
            count['short_connectors'] += 1
    expected = {('uz', 10), ('zu', 10)}
    if 7 not in reserve:
        expected.update({('pp', 3), ('cc', 3)})
    assert admissible == expected
    print('reserves', reserve, 'survivors', sorted(admissible))

for a, b in product(range(1, 10), repeat=2):
    assert min(a+b, 20-a-b) <= 10
    count['tip_overlap'] += 1

for tips in ("", "u", "z"):
    g = cell(tips)
    h = g.copy()
    h.remove_nodes_from("vb")
    for x, hub in product(h, range(2)):
        candidates = {d+1 for d in menu(g, x, "vb"[hub])}
        candidates.update(d+1+t for d in menu(g, x, "bv"[hub]) for t in (3, 6))
        ok = [d for d in range(2, 11) if not powers & {d+t for t in candidates}]
        # Set aside the one possible opposite-hub two-step exception.
        ok = [d for d in ok if d != 2 or "pc"[1-hub] != x]
        if ok:
            for p in "pc":
                assert nx.shortest_path_length(h, p, x)+min(ok) >= 4
                count['hub_prices'] += 1

# A simple quotient cycle avoiding new links would have been old.
for r in range(1, 17):
    for j in range(1, r+1):
        price = r+8*j+2*(r-j)
        assert price > 8
        if price <= 16:
            assert j == 1 and r <= 3
        count['ring_gaps'] += 1
    for t in (4, 8, 16, 32, 64, 128):
        if r >= 3 and 11*r-18 <= t:
            assert 5*r < t
            count['contraction_gaps'] += 1

# Price 14 between direct bare contacts, with a spare s-y route of 12.
for x, y in product("pcw", repeat=2):
    d = 14-(x == "w")-(y == "w")
    assert 32-d in pair(x, y, [3, 6, 12])
    count['long_reserve'] += 1
print(dict(sorted(count.items())))
