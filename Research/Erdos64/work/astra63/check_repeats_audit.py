"""Local controls for independent_repeats.md. Standard Python 3.10+.
No finite search over host orders and no external files.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations


def polygon(start, n):
    return [(start+i, start+(i+1) % n) for i in range(n)]


PHYSICAL = {'P': polygon(0, 5), 'T': polygon(0, 3),
            'F': polygon(0, 5) + polygon(5, 3) + [(0, 5), (2, 6)]}
PORTS = {'P': tuple(range(5)), 'T': tuple(range(3)), 'F': (1, 3, 4, 7)}
F_TYPES = {(1, 3): 'E', (1, 4): 'E', (1, 7): 'M',
           (3, 4): 'G', (3, 7): 'R', (4, 7): 'R'}
MENUS = {}


def thick(site, socket):
    return site == 'T' or (site == 'F' and socket == 7)


def kind(site, x, y):
    assert x != y and x in PORTS[site] and y in PORTS[site]
    if site == 'P':
        return 'C' if (x-y) % 5 in (1, 4) else 'B'
    if site == 'T':
        return 'T'
    return F_TYPES[tuple(sorted((x, y)))]


def local_paths(site, x, y):
    adj = {u: set() for pair in PHYSICAL[site] for u in pair}
    for u, v in PHYSICAL[site]:
        adj[u].add(v)
        adj[v].add(u)

    def dfs(path):
        if path[-1] == y:
            yield path
        else:
            for z in sorted(adj[path[-1]]):
                if z not in path:
                    yield from dfs(path+(z,))
    return {len(path)-1: path for path in dfs((x,))}


def check_menus():
    for site, sockets in PORTS.items():
        for x, y in permutations(sockets, 2):
            t = kind(site, x, y)
            lengths = set(local_paths(site, x, y))
            assert lengths == MENUS.setdefault(t, lengths)
    assert MENUS == {'C': {1, 4}, 'B': {2, 3}, 'T': {1, 2},
                     'G': {1, 4, 5, 6}, 'E': {2, 3, 5, 6, 7},
                     'M': {3, 4, 6, 7}, 'R': {3, 4, 5, 6, 7}}
    for t in sorted(MENUS):
        print(t, sorted(MENUS[t]))

    unit_sources = 'BTEMR'
    for t, u in combinations_with_replacement(unit_sources, 2):
        sums = {x+y for x in MENUS[t] for y in MENUS[u]}
        assert max(sums)-min(sums) >= 2
        assert sums == set(range(min(sums), max(sums)+1))
    print("All 15 pairs of counted increment types are contiguous.")


def check_ports():
    surviving = Counter()
    tested = 0
    switches = 0
    for left, right in combinations_with_replacement(('P', 'T', 'F'), 2):
        for x, y in permutations(PORTS[left], 2):
            for u, v in permutations(PORTS[right], 2):
                if thick(left, x) and thick(right, u):
                    continue
                if thick(left, y) and thick(right, v):
                    continue
                tested += 1
                a, b = kind(left, x, y), kind(right, u, v)
                if any(i+j+2 in (4, 8, 16) for i in MENUS[a] for j in MENUS[b]):
                    continue
                if (a, b) == ('B', 'T'):
                    continue  # an original double, already fused
                assert set((a, b)) in ({'M', 'C'}, {'M', 'G'})
                surviving[''.join(sorted((a, b)))] += 1
                if a == 'C':
                    # P receives F's doubled seams. Enter P from F's 1.
                    assert left == 'P' and right == 'F'
                    use, other = (x, y) if u == 1 else (y, x)
                    outside = {i for i in PORTS['P'] if i != use
                               and kind('P', use, i) == 'C'} - {other}
                    assert len(outside) == 1 and outside.isdisjoint((x, y))
                    for earlier in set(PORTS['F']) - {u, v}:
                        assert kind('F', earlier, 1) == 'E'
                        switches += 1

    assert set(surviving) == {'CM', 'GM'}
    print("Ordered port assignments for two seams", tested,
          "admissible misses", sorted(surviving.items()), "P switches", switches)

    for x in PORTS['F']:
        y = 3 if x in (1, 7) else 1
        assert kind('F', x, y) in 'ER' and not thick('F', y)
    for x, y, z in permutations(PORTS['F'], 3):
        if kind('F', x, y) == 'M':
            assert z in (3, 4) and kind('F', x, z) in 'ER'
    for incoming in PORTS['P']:
        good = [i for i in PORTS['P'] if i != incoming
                and kind('P', incoming, i) == 'C']
        assert len(good) == 2 and kind('P', *good) == 'B'
    print("F thin exits, changed M turns, and the P diagonal test passed.")


def check_prices(limit=18):
    # All multisets of between 3 and 'limit' logical turns, even those
    # without any realizable cyclic ordering. Keep only delta >= 0.
    stats = Counter()
    misses = Counter()
    powers = sum(1 << (1 << k) for k in range(2, 10))

    def visit(start, n, h, a, b, e, g, rich, mask):
        if n >= 3 and h >= 2*a:
            stats['profiles'] += 1
            delta = h-2*a
            S = 2*h+e
            L = (mask & -mask).bit_length()-1
            U = mask.bit_length()-1
            assert L == S+b and U == 2*S+delta-b+e+2*g
            interval = a+b+e >= 2 or rich
            if interval:
                assert mask.bit_count() == U-L+1
            if not (mask & powers):
                if interval:
                    assert delta+e+2*g < 3*b-2 and b > 0
                    if b == 1:
                        assert S & (S-1) == 0 and delta == e == g == 0
                    if b == 2:
                        assert ((S & (S-1) == 0 and delta+e+2*g <= 1)
                                or (S & (S+1) == 0 and delta+e+2*g <= 3))
                        if delta:
                            assert (delta, e, g) == (1, 1, 0)
                            misses['Z numerical profile'] += 1
                if b <= 1:
                    if a == e == g == 0:
                        misses['pure P'] += 1
                    elif b == e == 0 and a == 1:
                        assert not rich and (h == 3 or h >= 9)
                        assert g == 0 or (g == 1 and h == 3)
                        misses['one expanded T'] += 1
                    else:
                        assert b == 1 and e == g == delta == 0 and S & (S-1) == 0
                        misses['alternating'] += 1
        if n == limit:
            return
        for j in range(start, len(types)):
            t = types[j]
            after = 0
            for price in MENUS[t]:
                after |= mask << (price+1)  # one seam per logical turn
            visit(j, n+1, h+1+(t in 'MR'), a+(t in 'TMR'), b+(t == 'B'),
                  e+(t == 'E'), g+(t == 'G'), rich or t == 'R', after)

    types = tuple(sorted(MENUS))
    visit(0, 0, 0, 0, 0, 0, 0, False, 1)
    print("Logical turn multiset checks through", limit, "sites", stats['profiles'])
    print("Selected misses", sorted(misses.items()))


def z_example(q_to_v, mixed_output=None):
    # Open fragment only. Site p=0. An extra six-site prefix provides
    # seven consecutive ordinary P-P seams before the unique old diagonal.
    sites = {i: 'P' for i in range(-6, 2)}
    sites.update({i: 'T' if i % 2 == 0 else 'P' for i in range(2, 15)})
    sites[3] = 'F'
    p, s, q, v = 0, 1, 11, 14
    if mixed_output is not None:
        # Collapse the T/P pair at 12,13 into a single M or R site.
        # This expansion occurs in both suffixes and drops out of the middle.
        assert mixed_output in (1, 3)
        sites[12] = 'F'
        sites[13] = 'T'
        del sites[14]
        v = 13
    sockets = {}
    physical = set()
    for site, name in sites.items():
        for x, y in PHYSICAL[name]:
            physical.add(frozenset(((site, x), (site, y))))

    def seam(i, x, j, y):
        assert i != j and (i, j) not in sockets and (j, i) not in sockets
        assert x in PORTS[sites[i]] and y in PORTS[sites[j]]
        assert not (thick(sites[i], x) and thick(sites[j], y))
        for u, w in ((i, x), (j, y)):
            assert all(w != z for (a, _), z in sockets.items() if u == a)
        sockets[i, j], sockets[j, i] = x, y
        physical.add(frozenset(((i, x), (j, y))))

    for i in range(-6, v):
        x = {1: 2, 3: 3, 12: mixed_output or 1}.get(i, 1)
        y = {3: 1, 12: 7 if mixed_output else 0}.get(i+1, 0)
        seam(i, x, i+1, y)
    seam(p, 3, v, 1)
    seam(q, q_to_v, v, 2)
    assert [i for i in range(-5, v)
            if kind(sites[i], sockets[i, i-1], sockets[i, i+1]) == 'B'] == [s]
    assert all(sites[i] == 'P' for i in range(s-7, s+1))

    def physical_cycles(circuit):
        routes = {0: ()}
        for i, site in enumerate(circuit):
            x = sockets[site, circuit[i-1]]
            y = sockets[site, circuit[(i+1) % len(circuit)]]
            paths = local_paths(sites[site], x, y)
            routes = {n+price+1: route+tuple((site, j) for j in path)
                      for n, route in routes.items() for price, path in paths.items()}
        for n, cycle in routes.items():
            assert n == len(cycle) == len(set(cycle))
            assert all(frozenset((cycle[j-1], u)) in physical for j, u in enumerate(cycle))
        return set(routes)

    long = physical_cycles(list(range(p, v+1)))
    short = physical_cycles(list(range(q, v+1)))
    middle = physical_cycles(list(range(p, q+1))+[v])
    assert long == set(range(33, 63))
    assert short == set(range(9, 16))
    assert middle == (set(range(30, 54)) if q_to_v == 3 else set(range(29, 55)))
    assert 32 in middle
    shared = {None: "T/P", 1: "M", 3: "R"}[mixed_output]
    print("Open Z example, shared", shared, "q socket", q_to_v, "long/short/middle",
          [(min(r), max(r)) for r in (long, short, middle)])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check_menus()
    check_ports()
    check_prices()
    for mix in (None, 1, 3):
        for pivot in (3, 4):
            z_example(pivot, mix)
    print("All assertions passed.")
