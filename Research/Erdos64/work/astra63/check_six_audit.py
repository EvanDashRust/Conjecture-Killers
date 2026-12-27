"""Local and arithmetic controls for six_clusters.md. Python 3.10+.

The six geometric pieces are inputs. This checks the single-ear closure,
the menus, the continuation policy and the crucial price cases. The reduction
to single ears and the graph-level proof are in the written report.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations


# Undirected edges, sockets and named turn pairs.
PIECES = {
    'P': ('01 12 23 34 40', '01234',
          {'p': '01 12 23 34 40', 't': '02 13 24 30 41'}),
    'X': ('01 12 23 34 40 25 56 60', '13456',
          {'a': '34 56', 'b': '13 14 15 16', 'c': '35 46', 'd': '36 45'}),
    'R2': ('01 12 20 13 34 45 50', '2345',
           {'r': '23 25', 'a': '34 45', 's': '24', 'w': '35'}),
    'R4': ('01 12 20 13 34 45 50 46 63', '256',
           {'h': '25 56', 'v': '26'}),
    'R5': ('01 12 20 13 34 45 50 26 64', '356',
           {'h': '35 36 56'}),
    'R6': ('01 12 20 13 34 45 50 56 67 73', '2467',
           {'u': '26 27', 'e': '46 47', 'k': '24', 'g': '67'}),
}
EXPECTED = {
    'p': (2, 5), 't': (3, 4), 'a': (2, 5, 6), 'b': (3, 4, 6, 7),
    'c': (3, 5, 6), 'd': (4, 5, 7), 'r': (3, 4, 5, 6), 's': (4, 5),
    'w': (3, 4, 5), 'h': (3, 4, 5, 6, 7), 'v': (4, 5, 6, 7),
    'k': (4, 5, 7, 8), 'u': (4, 5, 6, 7, 8),
    'e': (3, 4, 6, 7, 8), 'g': (2, 5, 6, 7),
}
NORMAL = 'abrhue'
OTHER = 'cdswvkg'
SOCKETS = {s: x[1] for s, x in PIECES.items()}
PRICES = {}
TURN = {}


@lru_cache(None)
def paths(site, start, end):
    """One physical simple path per number of vertices, including the ends."""
    graph = defaultdict(set)
    for x, y in PIECES[site][0].split():
        graph[x].add(y)
        graph[y].add(x)

    def visit(seq):
        if seq[-1] == end:
            yield seq
        else:
            for z in sorted(graph[seq[-1]]):
                if z not in seq:
                    yield from visit(seq + (z,))
    return {len(seq): seq for seq in visit((start,))}


@lru_cache(None)
def prices(word):
    ans = {0}
    for t in word:
        ans = {x+y for x in ans for y in PRICES[t]}
    return frozenset(ans)


def dyadics(values):
    return sorted(val for val in values if val >= 4 and val & (val-1) == 0)


def hit(word):
    return dyadics(prices(''.join(sorted(word))))


def slack(t):
    return max(PRICES[t]) - 2*min(PRICES[t])


def geometries():
    for site, (edges, ports, groups) in PIECES.items():
        degrees = Counter(edges.replace(' ', ''))
        assert all(d in (2, 3) for d in degrees.values())
        assert sorted(x for x, d in degrees.items() if d == 2) == list(ports)
        for a, b in combinations(ports, 2):
            t, = [t for t, pairs in groups.items() if a+b in pairs or b+a in pairs]
            TURN[site, a, b] = TURN[site, b, a] = t
            lengths = tuple(sorted(paths(site, a, b)))
            assert lengths == PRICES.setdefault(t, lengths)
            assert set(lengths) & {2, 3, 4}  # duplicate, triangle, or square
    assert PRICES == EXPECTED
    assert set(PRICES) == set('pt'+NORMAL+OTHER)
    assert {t for t in NORMAL if slack(t) == 0} == set('ru')
    assert {t for t in NORMAL if slack(t) == 1} == set('bh')
    assert {t for t in NORMAL if slack(t) == 2} == set('ae')

    parallel = {''.join(sorted(ab)) for ab in combinations_with_replacement(PRICES, 2)
                if not hit(ab)}
    assert parallel == {''.join(sorted(a+b)) for a in 'pag' for b in 'dsk'}
    for site, ports in SOCKETS.items():
        for triple in combinations(ports, 3):
            assert any(TURN[site, x, y] not in 'pagdsk'
                       for x, y in combinations(triple, 2))
    print("Physical turn pairs", len(TURN)//2, "menus", len(PRICES))
    print("Surviving parallel pairs", sorted(parallel), "no triples")



def ear_closure():
    """Single-ear closure. See the report for the reduction from two ears."""
    items = {s: {frozenset(e) for e in spec[0].split()} for s, spec in PIECES.items()}
    items['T'] = {frozenset(e) for e in ('01', '12', '20')}

    def iso(edges, target):
        g = Counter(v for e in edges for v in e)
        f = Counter(v for e in target for v in e)
        if sorted(g.values()) != sorted(f.values()):
            return False
        assert all(v in (2, 3) for v in g.values())
        order = sorted(g, key=lambda x: (g[x], x))
        for low in permutations(sorted(x for x in f if f[x] == 2)):
            for high in permutations(sorted(x for x in f if f[x] == 3)):
                rename = dict(zip(order, low+high))
                if {frozenset(rename[x] for x in e) for e in edges} == target:
                    return True
        return False

    counts = Counter()
    all_cases = 0
    for site, edges in items.items():
        for x, y in combinations('012' if site == 'T' else SOCKETS[site], 2):
            t = 'T' if site == 'T' else TURN[site, x, y]
            vals = (2, 3) if site == 'T' else PRICES[t]
            assert {2, 3, 4}.intersection(vals)
            for length in range(1, 5):
                all_cases += 1
                if length == 1 and 2 in vals:
                    continue
                cycles = {value+length-1 for value in vals}
                if not {3, 5} & cycles or {4, 8} & cycles:
                    continue
                ear = x + 'XYZ'[:length-1] + y
                grown = edges | {frozenset(pair) for pair in zip(ear, ear[1:])}
                result, = [name for name, target in items.items() if iso(grown, target)]
                counts[site, t, length, result] += 1
    assert counts == {
        ('T', 'T', 4, 'R2'): 3, ('P', 'p', 2, 'R2'): 5, ('P', 't', 3, 'X'): 5,
        ('X', 'a', 2, 'R6'): 2, ('X', 'c', 1, 'R5'): 2,
        ('R2', 'a', 2, 'R4'): 2, ('R2', 's', 2, 'R5'): 1, ('R2', 'w', 3, 'R6'): 1,
    }
    print("Single-ear candidates", all_cases, "survivors", sum(counts.values()))
    for (site, t, length, result), number in sorted(counts.items()):
        print(" ", site, t, "+", length, "->", result, "multiplicity", number)



def arithmetic():
    # A fixed core with the top three prices U-2,U-1,U admits the whole
    # interval [U-2+2k,U+5k] after k extra p sites. For k >= U-6 this
    # contains a power by its margin. Check every smaller eligible k.
    def tail(core, min_order=3):
        values = prices(core)
        U = max(values)
        assert {U-2, U-1, U} <= values, core
        start = max(0, min_order-len(core))
        cutoff = max(start, U-6)
        assert U+5*cutoff >= 2*(U-2+2*cutoff)-2
        return {len(core)+k for k in range(start, cutoff)
                if not hit(core+'p'*k)}

    assert all(max(b-a for a, b in zip(row, row[1:])) <= 3
               for row in PRICES.values())
    for core in ['tt', 'tb', 'tc', 'td', 'te', 'tk', 'ts', 'sb', 'bb', 'bc', 'bd',
                 'r', 'h', 'u', 'w', 'v']:
        values = prices(core)
        assert max(values) - min(values) >= 2
        assert max(values) - min(values) + 1 == len(values), core
    for base, larger in [('a', 'g'), ('b', 'e'), ('d', 'k'), ('p', 'a')]:
        assert set(PRICES[base]) <= set(PRICES[larger])

    for t in NORMAL+OTHER:
        assert tail('t'+t) == ({3} if t == 's' else set())
        assert tail('tt'+t, 4) == set()
    for core in ('aa', 'ab', 'ac', 'ad', 'bb', 'bc', 'bd', 'sa', 'sb'):
        assert tail(core) == ({6} if core == 'sa' else set())
    assert 32 in prices('saappp')
    assert not tail('tt') and not tail('ttt', 4)
    assert all(hit('t'+'p'*(n-1)) for n in (3, 4, 6, 7))
    assert all(hit('t'*t+'p'*(4-t)) for t in range(5))
    assert all(not tail(t) for t in 'rhuwveg')
    small = {(n, t) for n in range(3, 8) for t in NORMAL+OTHER
             if not hit(t+'p'*(n-1))}
    assert small == {(4, 'c'), (5, 'b'), (6, 's')}
    print("Top-three-price tails passed. Single non-P misses through 7", sorted(small))

    # Small special circuits that arise after a switch.
    assert 16 in prices('stb')
    assert 16 in prices('saptt')
    for t in NORMAL+OTHER:
        assert all(16 in prices('st'+t+'p'*j) for j in (1, 2))
    assert all(min(prices('st'+t+'ppp')) == 16 for t in 'cr')
    assert all(hit('t'+t+'p') for t in 'wabcd')
    print("Exceptional middle and three-site circuits passed.")


def policy(site, arrival, first=False, back=None, four_on_base=False):
    """Available exits. back is the socket with another seam to predecessor."""
    assert site != 'P'
    options = set(SOCKETS[site]) - {arrival}
    if site == 'X':
        if arrival == '1':
            return options
        return {y for y in options if TURN[site, arrival, y] in ('ab' if first else 'b')}
    if site in ('R4', 'R5'):
        return {y for y in options if TURN[site, arrival, y] == 'h'}
    if site == 'R6':
        return set('67') if arrival in '24' else {'4'}
    assert site == 'R2'
    if arrival == '2':
        return set('35')
    if arrival == '4':
        return set('35') - {back}
    if back == '4':
        return {'2'}
    return set('24') if first and four_on_base else {'4'}


def continuation():
    # Each state is an arrival and a chosen departure. If R2 sends through
    # 2 on an r turn, its socket 4 already goes to an earlier site.
    transitions = set()
    immediate = Counter()
    for site in SOCKETS.keys() - {'P'}:
        for entry in SOCKETS[site]:
            for first, four_on_base in ((False, False), (True, False), (True, True)):
                for back in [None]+sorted(set(SOCKETS[site])-{entry}):
                    if back is not None:
                        pair = TURN[site, entry, back]
                        if not any(not hit(pair+t) for t in ('pt' if first else NORMAL+OTHER)):
                            continue
                    options = policy(site, entry, first, back, four_on_base)
                    assert options and back not in options and entry not in options
                    labels = {TURN[site, entry, x] for x in options}
                    assert labels <= set(NORMAL)
                    for depart in options:
                        blocked = site == 'R2' and depart == '2'
                        if blocked:
                            assert back == '4' or first and four_on_base
                        transitions.add((site, entry, depart, blocked))
                    if not first and all(slack(t) == 0 for t in labels):
                        if len(options) == 1:
                            assert site == 'R2' and back == '4' and options == {'2'}
                            immediate['forced r'] += 1
                        else:
                            x, y = sorted(options)
                            assert entry == '2' and site in ('R2', 'R6')
                            together = TURN[site, x, y]
                            assert together in 'wg'
                            assert hit(together+'p') and hit(together+'t')
                            immediate['two neutrals'] += 1

    pivots, positive_predecessors = set(), set()
    for site, entry, depart, blocked in sorted(transitions):
        for free in set(SOCKETS[site]) - {entry, depart}:
            if blocked and free == '4':
                continue
            original = TURN[site, entry, depart]
            after = TURN[site, depart, free]
            if after == 's':
                assert site == 'R2' and depart == '4' and free == '2'
                assert original == 'a' and slack(original) > 0
                pivots.add((site, entry, depart, free))
            # The new R2 would choose a from its outer arrival to socket 4,
            # except that 4 returns to this predecessor via a parallel edge.
            if not hit(after+'a'):
                assert after in 'dsk' and slack(original) > 0
                positive_predecessors.add((site, entry, depart, free))
    assert len(pivots) == 2
    assert {site for site, *_ in positive_predecessors} == {'X', 'R2', 'R6'}
    print("Fresh transitions", len(transitions), "s-pivot triples", sorted(pivots))
    print("Parallel-predecessor states with positive slack", len(positive_predecessors),
          "neutral choice controls", sorted(immediate.items()))

    # First-site two-return choices. No triple of parallel seams exists, so
    # four X exits after arrival at 1 reach at least two different sites.
    assert len(policy('X', '1', first=True)) == 4
    for entry in '3456':
        x, y = sorted(policy('X', entry, first=True))
        assert TURN['X', x, y] == 'b'
    for site in ('R2', 'R6'):
        x, y = sorted(policy(site, '2', first=True))
        assert all(hit(TURN[site, x, y]+p) for p in 'pt')
    x, y = sorted(policy('R2', '4', first=True))
    assert TURN['R2', x, y] == 'w'
    for entry in '35':
        assert policy('R2', entry, first=True, four_on_base=True) == set('24')


def switches():
    count = 0
    for site, ports in SOCKETS.items():
        for previous, x, y in permutations(ports, 3):
            if TURN[site, x, y] not in 'dsk':
                continue
            choices = [TURN[site, previous, z] for z in (x, y)]
            assert any(t in NORMAL and slack(t) > 0 for t in choices)
            for used, replacement in (choices, choices[::-1]):
                if used in 'ab':
                    assert replacement in 'bcr'
                    if used == 'a':
                        assert replacement in 'cr'
                if site == 'R6':
                    assert set(choices) == set('ue')
            count += 1
    # The original normal turn at X can be b while its two forward exits
    # form c only if the incoming socket is 1.
    for previous, forward, shortcut in permutations(SOCKETS['X'], 3):
        if TURN['X', previous, forward] == 'b' and TURN['X', forward, shortcut] == 'c':
            assert previous == '1' and TURN['X', previous, shortcut] == 'b'
    for incoming in SOCKETS['P']:
        others = set(SOCKETS['P']) - {incoming}
        good = {x for x in others if TURN['P', incoming, x] == 'p'}
        bad = others-good
        assert TURN[('P', *sorted(good))] == 't'
        for x in good:
            assert all(TURN['P', x, y] == 't' for y in good-{x})
        for x in bad:
            assert {TURN['P', x, y] for y in good} == {'p', 't'}
    print("Parallel and changed-seam checks passed for", count, "ordered predecessor triples.")



def end_shapes(limit=24):
    """Check the candidates for a longer good suffix against its two companion cycles.

    Ordinary path turns, forward turns, backward turns at q are generated from
    triples of distinct physical sockets. No global host is assumed.
    """
    triples = defaultdict(set)
    for site, ports in SOCKETS.items():
        for i, o, link in permutations(ports, 3):
            old = TURN[site, i, o]
            if old not in 'p'+NORMAL:
                continue
            forward = TURN[site, o, link]
            backward = TURN[site, i, link]
            triples[old].add((forward, backward))
            if backward == 's':
                assert site == 'R2' and {old, forward} == {'r', 'a'}
            if old == 'a' and forward == 'b':
                assert site == 'X' and link == '1' and backward == 'b'
    stats = Counter()
    examples = set()

    def consider(word):
        n = len(word)
        if hit(word):
            return
        for q in range(1, n-2):
            for forward, backward in sorted(triples[word[q]]):
                stats['tested'] += 1
                if hit(forward+word[q+1:]):
                    continue
                if hit(word[:q]+backward+'t'):
                    continue
                if set(word) <= set('pt'):
                    assert n-1 >= 7
                    if n-1-q < 4:
                        assert q == 1 and word[0] == backward == 't'
                    stats['pure survivors'] += 1
                else:
                    assert q == 1 and word[0] not in 'pt' and set(word[1:]) == {'p'}
                    assert n == 4 and word[0] == 'c' or n >= 6
                    stats['shape (2) survivors'] += 1
                    examples.add((n, word[0]))

    for n in range(4, limit+1):
        for t in PRICES:
            consider(t+'p'*(n-1))
        for j in range(1, n-1):
            for t in NORMAL:
                consider('p'*j+t+'p'*(n-j-1))
            if n == 6:
                consider('s'+'p'*(j-1)+'a'+'p'*(n-j-1))
    assert stats['pure survivors'] and (4, 'c') in examples
    print("Direct good-exit candidates through", limit, "sites", sorted(stats.items()))


def last_reclosure():
    # Only d=0,1 and k<=4 require checks when the alternate interval fills.
    # For D>=16 the worst lower constraint is at D=16. The upper test
    # cancels N. For D=8 the indicated target is 16 or 32.
    rows = []
    for d in (0, 1):
        for k in range(5):
            distance = k+d+2
            if distance == 4 or distance < 3:
                continue
            upper_bonus = 2 if (k, d) == (0, 1) else 0
            for D in (8, 16):
                N = D-5-2*d
                if N < 3:
                    continue
                lower_cap = N+2*k+10
                upper_floor = 2*N+5*k+12+upper_bonus
                target = 32 if D == 8 and k >= 3 else 2*D
                assert lower_cap <= target <= upper_floor
                rows.append((d, k, D, target))
    print("Small reclosure cases (d,k,D,target)", rows)

    # With the one fresh b, the only unfilled case after retaining any
    # non-P type has a hit from the two-non-P or one-t test.
    for t in PRICES:
        if t == 'p':
            continue
        core = 'b'+t
        if max(prices(core))-min(prices(core))+1 == len(prices(core)):
            continue
        assert t in 'ag'
        assert all(hit(core+'p'*k) for k in range(1, 20))
    for t in ('p', 't'):
        core = 'ttb'+t
        assert max(prices(core)) - min(prices(core)) + 1 == len(prices(core))
    # The earlier old-t shortcut has two t turns and one b regardless
    # of the retained turn at z.
    for t in 'pt':
        vals = prices('ttb'+t)
        assert min(vals) <= 12 and max(vals) >= 19
        assert len(vals) == max(vals)-min(vals)+1


class Fragment:
    """Open subcubic physical fragments. Unused sockets remain unpaired."""
    def __init__(self, sites):
        self.sites = sites
        self.link = {}
        self.graph = set()
        for i, s in enumerate(sites):
            for x, y in PIECES[s][0].split():
                self.graph.add(frozenset(((i, x), (i, y))))

    def seam(self, i, a, j, b):
        assert i != j and (i, j) not in self.link
        for v, s in ((i, a), (j, b)):
            assert s in SOCKETS[self.sites[v]]
            assert not any(u == v and x == s for (u, _), x in self.link.items())
        self.link[i, j], self.link[j, i] = a, b
        self.graph.add(frozenset(((i, a), (j, b))))

    def cycle(self, order):
        assert len(set(order)) == len(order)
        routes = {0: ()}
        for j, site in enumerate(order):
            a = self.link[site, order[j-1]]
            b = self.link[site, order[(j+1) % len(order)]]
            segment = paths(self.sites[site], a, b)
            routes = {n+m: route+tuple((site, x) for x in path)
                      for n, route in routes.items() for m, path in segment.items()}
        for n, route in routes.items():
            assert n == len(route) == len(set(route))
            assert all(frozenset((route[j-1], v)) in self.graph for j, v in enumerate(route))
        return set(routes)


def old_t_example(exit_socket):
    # i=0, j=1, p0=7, q=8, z=10. The three r and two u turns give N=17.
    sites = ['P', 'P', 'R2', 'R2', 'R2', 'R6', 'R6', 'X', 'P', 'P', 'P']
    frag = Fragment(sites)
    incoming = [None, '0', '2', '2', '2', '2', '2', '1', '0', '0', '0']
    outgoing = ['1', '2', '3', '3', '3', '6', '6', '3', '1', '1', None]
    for i in range(10):
        frag.seam(i, outgoing[i], i+1, incoming[i+1])
    frag.seam(7, '5', 10, '1')
    frag.seam(8, '2', 10, '4')
    frag.seam(0, '3', 10, exit_socket)
    assert not dyadics(frag.cycle([7, 8, 9, 10]))
    assert not dyadics(frag.cycle([8, 9, 10]))
    assert not dyadics(frag.cycle([7, 8, 10]))
    before = frag.cycle(list(range(11)))
    after = frag.cycle(list(range(8))+[10])
    assert before == set(range(33, 64))
    assert after == (set(range(28, 55)) if exit_socket == '2' else set(range(29, 54)))
    assert not dyadics(before) and dyadics(after) == [32]
    print("Old t example, exit", exit_socket, "original [33,63], shortcut",
          (min(after), max(after)), "hits", dyadics(after))


def single_b_example():
    # The good-link choice really matters in this partial physical graph.
    # All path sites are P. 42 indexes the fresh X, with i=40 and z=41.
    frag = Fragment(['P']*42+['X'])
    for j in range(41):
        frag.seam(j, '1', j+1, '0')
    frag.seam(0, '2', 41, '1')
    frag.seam(8, '4', 41, '4')
    frag.seam(41, '2', 42, '1')
    frag.seam(42, '3', 40, '4')
    circuits = [list(range(42)), list(range(8, 42)), list(range(9))+[41],
                [40, 41, 42], list(range(41))+[42, 41], list(range(8, 41))+[42, 41]]
    values = [frag.cycle(order) for order in circuits]
    assert all(not dyadics(row) for row in values[:-1])
    assert values[-1] == set(range(73, 176))
    assert dyadics(values[-1]) == [128]
    print("Single b example, orders", [len(row) for row in circuits],
          "physical hits", [dyadics(row) for row in values])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    geometries()
    ear_closure()
    arithmetic()
    continuation()
    switches()
    end_shapes()
    last_reclosure()
    old_t_example('2')
    old_t_example('3')
    single_b_example()
    print("All assertions passed.")
