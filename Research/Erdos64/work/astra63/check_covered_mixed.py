"""Finite controls for the triangle/pentagon coverage argument. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product


def ring(a, n):
    return [(a+x, a+(x+1) % n) for x in range(n)]


def theta(a):
    return ring(a, 5)+[(a+x, a+y) for x, y in [(2, 5), (5, 6), (6, 0)]]


def network(edges, thick=()):
    adj = {}
    for x, y in edges:
        assert x != y
        assert y not in adj.setdefault(x, set())
        adj[x].add(y)
        adj.setdefault(y, set()).add(x)
    assert all(2 <= len(A) <= 3 for A in adj.values())
    ports = sorted(x for x, A in adj.items() if len(A) == 2)
    assert set(thick) <= set(ports)

    def paths(i, j, seen):
        if i == j:
            yield len(seen)  # augmented with one seam
        else:
            for k in adj[i]-seen:
                yield from paths(k, j, seen | {k})

    return {(i, j): (tuple(sorted(set(paths(i, j, {i})))),
                     int(i in thick)+int(j in thick))
            for i, j in combinations(ports, 2)}


P = ring(0, 5)
X = theta(0)
Y = X+ring(10, 5)+[(3, 10), (6, 11)]
Z = X+theta(10)+[(3, 13), (6, 14)]
W = Y+ring(20, 5)+[(1, 20), (13, 22)]
L = ring(0, 3)+ring(3, 5)+ring(8, 5)+[(0, 3), (1, 8), (4, 9)]
B = (ring(0, 5)+ring(5, 5)+ring(10, 3)+ring(13, 3)
     + [(0, 5), (1, 10), (6, 11), (4, 13), (9, 14)])
macro = {'Y': network(Y), 'Z': network(Z), 'W': network(W),
         'L': network(L, (2,)), 'B': network(B, (12, 15))}
M = dict(T=(2, 3), p=(2, 5), t=(3, 4), a=(2, 5, 6), b=(3, 4, 6, 7),
         c=(3, 5, 6), d=(4, 5, 7))
basic = tuple(M)
C = {x: -1 if x == 'T' else 1 for x in M}
Xpair = {(i, j): next(x for x in 'abcd' if M[x] == s)
         for (i, j), (s, z) in network(X).items()}
assert set(Xpair.values()) == set('abcd')
assert {x: sum(x == y for y in Xpair.values()) for x in 'abcd'} == dict(a=2, b=4, c=2, d=2)

def Xtype(i, j):
    return Xpair[min(i, j), max(i, j)]


codes = {}
for site, rows in macro.items():
    for pair, (s, z) in rows.items():
        if (s, z) not in codes:
            code = site+''.join(map(lambda n: f"{n:02d}", pair))
            codes[s, z] = code
            M[code], C[code] = s, 1-z
S = {x: M[x][-1]-2*M[x][0] for x in M}
# Exclude the last pentagon's same-pentagon turns in W and the two
# triangular ports together at B from the internal high list.
forbidden = {codes[macro['W'][pair]] for pair in combinations((21, 23, 24), 2)}
strong = sorted(k for k in codes.values() if C[k] >= 0 and S[k]-C[k] >= 3 and k not in forbidden)
Yspecial = codes[macro['Y'][12, 13]]
assert Yspecial == codes[macro['Y'][13, 14]] and M[Yspecial] == (2, 5, 9, 10, 12)
print("physical menus", len(codes), "high menus", len(strong))
for name, rows in macro.items():
    live = Counter(i for pair, row in rows.items() if codes[row] in strong for i in pair)
    assert min(live[i] for pair in rows for i in pair) >= 2
    print("high exits", name, sorted(live.items()))
    for pair, row in rows.items():
        k = codes[row]
        assert S[k]-C[k] >= -2
        if k == Yspecial:
            assert name == 'Y' and pair in [(12, 13), (13, 14)]
        assert max(j-i for i, j in zip(M[k], M[k][1:])) <= 6

# Independent passage sums, bit i set for attainable augmented price i.
def extend(v, letters):
    for key in letters:
        w = 0
        for d in M[key]:
            w |= v << d
        v = w
    return v


def mask(letters):
    return extend(1, letters)


def hitnum(v):
    k = 4
    while k < v.bit_length():
        if (v >> k) & 1:
            return True
        k *= 2
    return False


def hit(letters):
    return hitnum(mask(letters))


def bonus(letters):
    return sum(S[x] for x in letters)


def low(letters):
    return sum(M[x][0] for x in letters)

# List geometrically excluded or already merged two-site returns.
for name, rows in macro.items():
    for ij, row in rows.items():
        k = codes[row]
        for x in (*basic, *codes.values()):
            if hit((x, k)):
                continue
            assert ((name, ij, x) in [
                ('Y', (12, 14), 'T'), ('L', (5, 7), 'T'),
                ('L', (5, 10), 'T'), ('L', (10, 12), 'T'), ('Y', (1, 13), 't'),
                ('L', (6, 11), 't')]), (name, ij, x)
assert all(hit((x, codes[macro['Y'][12, 14]])) for x in 'pt')
assert not any(hit(("T", x)) is False for x in 'abcd')
assert all(hit(("t", "t", Yspecial)+('t',)*q+('p',)*p)
           for q, p in product(range(2), range(3)))


def absorbs(bits):
    while bits:
        a = (bits & -bits).bit_length()-1
        shifted = bits >> a
        width = (shifted ^ (shifted+1)).bit_length()-2
        if width >= 5 and width-a >= -2:
            return True
        bits = (shifted >> (width+1)) << (a+width+1)
    return False


# All completion words beyond each initial list are generated via packets.
# Every one has nonnegative surplus and maximum gap at most six.
normal = ['p', 'a', 'b']+strong
positive = [x for x in normal if C[x] == 1]
packets = [(x,) for x in normal]+[(x, 'T') for x in positive]
for packet in packets:
    bits = mask(packet)
    prices = [i for i in range(bits.bit_length()) if bits >> i & 1]
    assert bonus(packet) >= 0
    assert all(y-x <= 6 for x, y in zip(prices, prices[1:]))


def classify(title, seeds, need, cap):
    steps = Counter()
    failures = set()

    def check(word, bits, start, depth):
        steps[depth] += 1
        if absorbs(bits):
            return
        if len(word) >= 2 and not hitnum(bits):
            failures.add(tuple(sorted(word)))
        assert depth < cap, (title, word)
        for j in range(start, len(packets)):
            extra = packets[j]
            check(word+extra, extend(bits, extra), j, depth+1)

    for seed in seeds:
        balance = sum(C[x] for x in seed)-need
        for short in product(positive, repeat=max(0, -balance)):
            for t in range(max(0, balance)+1):
                word = seed+short+('T',)*t
                check(word, mask(word), 0, 0)
    print(title, "nodes by depth", sorted(steps.items()), "misses", sorted(failures))
    return failures


def bag(*x):
    return tuple(sorted(x))


exception = bag(Yspecial, 't', 'p', 'p', 'p')
bad_two = {bag('T', codes[macro[name][ij]]) for name, ij in
           [('Y', (12, 14)), ('L', (5, 7)), ('L', (5, 10))]}
assert classify("no old diagonal", [(x,) for x in codes.values()]+[
    (x, y) for x in basic for y in strong], 0, 7) == bad_two | {exception}
assert classify("one old with high", [('t', x, y)
                for x in basic for y in strong], 1, 5) <= {exception}
assert not classify("one old with macro pivot",
                    [(x, 't')+('p',)*6 for x in codes.values()], 7, 3)


def sponsorship():
    count = 0
    for D in (3, 4):
        for i, j, z in permutations((1, 3, 4, 5, 6), 3):
            old, fw, back = Xtype(i, j), Xtype(j, z), Xtype(i, z)
            if old not in "ab" or hit(fw+"p"*D):
                continue
            assert fw == ("c" if D == 3 else "b")
            for c1, c2 in [('p', 't'), ('t', 'p')]:
                straight = mask(old+'p'*(D-1)+'t')
                bypass = mask(back+c1)
                second = mask(old+'t'+c2)
                full = straight | bypass | second
                assert any((full >> a) & ((1 << (a+6))-1) == (1 << (a+6))-1
                           for a in range(4, 16)), (D, i, j, z)
                count += 1
    print("successful full-section changes", count)


sponsorship()

positive = ['p', 'a', 'b']
packets = [(x,) for x in positive]+[(x, 'T') for x in positive]
short_mixed = {bag('T', 'a', 'p'), bag('T', 'a', 'a')}
assert classify("T plus X and no P diagonal",
                [('T', x) for x in "abcd"], 0, 8) == short_mixed

# Suffix with one old t turn s just inside the first pivot.
# Two test exits at the terminal, and the closing turn at the second pivot.
def tp(i, j):
    return 'p' if (i-j) % 5 in (1, 4) else 't'


def triples(sites, lookup):
    return {(lookup(x, y), lookup(y, z), lookup(x, z))
            for x, y, z in permutations(sites, 3)}


P3 = triples(range(5), tp)
X3 = triples((1, 3, 4, 5, 6), Xtype)
all3 = P3 | X3 | {('T', 'T', 'T')}
# At the terminal the first two turns use the original incoming edge.
terminals = {(u, v, r) for u, v, r in all3 if u in 'pabT' and v in 'pabT'}
# At the later pivot they are old, forward, backward.
later = {(o, f, b) for o, f, b in all3 if o in 'ptabT'}


@lru_cache(None)
def inventories(left, right):
    # There are t triangle vertices in the open segment, and n others.
    # w is the number of ordinary-to-ordinary seams on this segment.
    h = int(left == 'T')+int(right == 'T')
    rows = []
    for w in range(4):
        for t in range(6):
            n = t+w+h-1
            for a in range(min(n, 2)+1):
                for b in range(n+1-a):
                    word = 'T'*t+'p'*(n-a-b)+'a'*a+'b'*b
                    rows.append((word, low(word), bonus(word), w))
        # Long row. All 16 residues are allowed; no length is truncated.
        for a in range(3):
            for residue in range(16):
                rows.append((None, residue, w-1+h+a, w))
    return tuple(rows)


def miss(word, *segments):
    if all(seg[0] is not None for seg in segments):
        W = word+''.join(seg[0] for seg in segments)
        return len(W) >= 3 and not hit(W)
    L = low(word)+sum(seg[1] for seg in segments)
    S = bonus(word)+sum(seg[2] for seg in segments)
    # Positive distance to the preceding power, a multiple of 16.
    # This congruence is a necessary test only.
    return 2*((L-1) % 16+1) < -S

def old_turn_check():
    stats = Counter()
    for first, second, pair in sorted(terminals):
        for old, fwd, back in sorted(later):
            if old == first == 'T':  # later pivot's chord is a T-T seam
                continue
            for d in (1, 2, 3):  # s-i
                for pos in range(1, d+2):
                    # pos <= d means j=i+pos before or at s.
                    # pos = d+1 stands for every j > s.
                    if pos < d and old != 'p' or pos == d and old != 't':
                        continue
                    if pos > d and old == 't':
                        continue
                    if pos <= d:
                        X = 'p'*(pos-1)
                        Y = 'p'*(d-pos-1)+'t' if pos < d else ''
                        lefts = (('', 0, 0, 0),)
                        rights = inventories('p', first)
                    else:
                        X, Y = 'p'*(d-1)+'t', ''
                        lefts = inventories('p', old)
                        rights = inventories(old, first)
                    mid = 't'+X+back+pair
                    short = fwd+Y+second
                    long = 't'+X+old+Y+first
                    fixed = d+int(first != 'T')
                    A = [x for x in lefts if x[3]+fixed <= 3 and miss(mid, x)]
                    if not A:
                        continue
                    for y in rights:
                        if y[3]+fixed > 3 or not miss(short, y):
                            continue
                        for x in A:
                            if x[3]+y[3]+fixed > 3:
                                continue
                            stats["checked"] += 1
                            if not miss(long, x, y):
                                continue
                            # Exactly a triangle piece facing two pentagons
                            # at adjacent turns, already grouped.
                            assert y[0] is not None and sorted(short+y[0]) == sorted("pTp"), (
                                first, second, pair, old, fwd, back, d, pos, x, y)
                            stats["TPP"] += 1
    print("one-old triples", dict(stats))


old_turn_check()

# Small pure-tail tests used when a single X remains.
for h in range(3, 8):
    misses = {x for x in 'abcd' if not hit(x+'p'*(h-1))}
    assert misses == {4: {'c'}, 5: {'b'}}.get(h, set()), (h, misses)
    if h >= 4:
        assert all(hit(x+'tt'+'p'*(h-3)) for x in 'abcd')
print("short X tails checked")
