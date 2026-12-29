"""Independent finite controls for mixed_factor.md. Python 3.10+."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations

# Coordinates are incoming/outgoing socket numbers in the physical piece.
parts = {"P": (0, 1, 2, 3, 4), "T": (0, 1, 2), "U": (1, 3, 4, 7)}
sets = {}
turn = {}


def build(piece, cycles, seams):
    adj = {}
    for loop in cycles:
        for i, u in enumerate(loop):
            adj[u] = {loop[i-1], loop[(i+1) % len(loop)]}
    for u, v in seams:
        adj[u].add(v)
        adj[v].add(u)
    assert {u for u in adj if len(adj[u]) == 2} == set(parts[piece])
    assert all(2 <= len(n) <= 3 for n in adj.values())

    def paths(x, y, seen):
        if x == y:
            yield len(seen)  # path edges + seam
        else:
            for v in adj[x]-seen:
                yield from paths(v, y, seen | {v})
    for x, y in permutations(parts[piece], 2):
        if piece == "T":
            key = "T"
        elif piece == "P":
            key = "A" if y in adj[x] else "D"
        else:
            A = {x, y}
            key = "G" if A == {3, 4} else "H" if A == {1, 7} else "J" if 7 in A else "F"
        turn[piece, x, y] = key
        values = tuple(sorted(set(paths(x, y, {x}))))
        assert sets.setdefault(key, values) == values


build("P", [list(range(5))], [])
build("T", [list(range(3))], [])
build("U", [list(range(5)), [5, 6, 7]], [(5, 0), (6, 2)])
print("augmented price sets", dict(sorted(sets.items())))
dyads = sum(1 << p for p in [4, 8, 16, 32, 64, 128, 256, 512])


def add(B, key):
    mask = 0
    for i in sets[key]:
        mask |= B << i
    return mask


@lru_cache(None)
def prices(word):
    return add(prices(word[:-1]), word[-1]) if word else 1


def hit(word):
    return (prices(''.join(sorted(word))) & dyads) != 0


for K in "FGHJ":
    assert hit("T" + K) and hit("D" + K)
for n in "AD":
    for m in "AD":
        assert hit(n+m)
for x in parts["U"]:
    assert any(turn["U", x, y] in "FJ" for y in (1, 3, 4) if y != x)

for a, b, c, d in permutations(range(5), 4):
    if turn["P", a, b] == turn["P", c, d] == "D":
        assert any(turn["P", a, x] == turn["P", b, y] == "A"
                   for x, y in ((c, d), (d, c)))
print("double seams and shared all-bad triangles checked")


def power(n):
    return n > 0 and not n & (n-1)


# Count all turn multiplicities through 16, even allowing infeasible orders.
count = [0, 0, 0, 0]
for h in range(2, 17):
    for letters in combinations_with_replacement(sorted(sets), h):
        word = ''.join(letters)
        t, a, q, f, g, b, j = [word.count(c) for c in "TADFGHJ"]
        k = h+b+j
        w = a+q+f+g-t
        if w < 0:
            continue
        L = 2*k+f+q
        R = 2*L+w+f+2*g-3*q
        mask = prices(word)
        assert R == mask.bit_length()-1 and (mask & -mask) == 1 << L
        if t+q >= 2:
            assert mask == (1 << (R+1))-(1 << L)
        count[0] += 1
        if hit(word):
            continue
        if q == 1 and h != a+q:
            count[1] += 1
            assert w == f == g == 0 and power(k)
        if q == 2 and w:
            count[2] += 1
            assert w == f == 1 and g == 0 and power(k+1)
        if q == 0 and g+b <= 1:
            count[3] += 1
            assert (a == h or a == h-1 and (t == 1 or b == 1)
                    or h == 3 and g == t == a == 1), word
print("type counts, misses at one, two and zero bad turns", count)


def tri(label, socket):
    return label == "T" or (label == "U" and socket == 7)


def can_join(l, x, r, y):
    return not (tri(l, x) and tri(r, y))


# An initial site with forward turn only. The closing seam enters the
# pivot at x, the directed path leaves it at y. Internal U choices are F,J.
# For gaps too close to the beginning, we allow a predecessor run of P's
# of arbitrary length. A bad turn nevertheless has a P predecessor.
def choices(allowed):
    # Use symmetries of each piece but preserve both socket colors
    # and the possible indexed third edge at a later pivot.
    chosen = set()
    for (l, x, y), typ in turn.items():
        if typ not in allowed:
            continue
        key = typ, tri(l, x), tri(l, y)
        if key not in chosen:
            chosen.add(key)
            yield l, x, y

initial = list(choices(sets))
internal = list(choices("TADFJ"))
ends = list(choices("TAFJ"))
N = 10
totals = {"P": 0, "T": 0, "U": 0}
surviving_first = {"P": 0, "T": 0, "U": 0}


def examine(seq, first, last, word):
    # x at the terminal is the incoming socket, y goes to the earlier pivot.
    terminal, x, y = last
    i, u, _ = first
    if terminal == "U":
        if tri(terminal, y):
            return
    else:
        if len(seq) == 1:  # two distinct pivots require at least two sites
            return
        if terminal == "T" and len(seq) == 2:
            return  # T cannot have a parallel edge to its predecessor
        if terminal == "P" and all(a[0] == "P" for a in seq):
            return  # precisely the desired pure tail
    if not can_join(terminal, y, i, u):
        return
    totals[terminal] += 1
    assert len(seq) == len(word)
    if hit(word+turn[last]):
        return
    surviving_first[terminal] += 1
    assert terminal != "U"
    for y2 in parts[terminal]:
        if y2 == x or y2 == y or turn[terminal, x, y2] not in "AT":
            continue
        for p in range(1, len(seq)):
            site, old_in, old_out = seq[p]
            for z in set(parts[site])-{old_in, old_out}:
                if not can_join(site, z, terminal, y2):
                    continue
                if p == len(seq)-1 and (terminal != "P" or site != "U"):
                    continue  # closing parallel is allowed only into U here
                short = turn[site, z, old_out]+word[p+1:]+turn[terminal, x, y2]
                middle = word[:p]+turn[site, old_in, z]+turn[terminal, y2, y]
                assert hit(short) or hit(middle), (seq, last, p, z, word, short, middle)


def visit(seq, word):
    end, _, y = seq[-1]
    for last in ends:
        if can_join(end, y, last[0], last[1]):
            examine(seq, seq[0], last, word)
    if len(seq) == N-1:
        return
    for step in internal:
        if not can_join(end, y, step[0], step[1]):
            continue
        if turn[step] == "D":
            if any(a[0] != "P" for a in seq[-7:]) or "D" in word[1:][-6:]:
                continue
        visit(seq+[step], word+turn[step])


for first in initial:
    visit([first], turn[first])
print("terminal tests through", N, totals)
print("survived first suffix before second pivot", surviving_first)
print("no admissible endpoint outside pure P tail")
