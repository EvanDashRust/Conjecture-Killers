"""Finite successor certificate for chorded_heptagons.md. Run with assertions."""
from functools import lru_cache
from itertools import combinations


letters = "ABCFGJ"
between = ".ABC"
menu = dict(A=(2, 7), B=(3, 6), C=(4, 5), F=(2, 6, 7),
            G=(3, 5, 6), J=(3, 4, 6, 7), E=(3, 4, 5, 6, 7))
dist = {x: min(v)-1 for x, v in menu.items()}
bonus = {x: max(v)+dist[x]-8 for x, v in menu.items()}
arrivals = ((False, 0), (True, 1), (True, 3), (True, 4))


def delta(i, j):
    return min((i-j) % 7, (j-i) % 7)


def turn(chorded, i, j):
    if chorded:
        p = tuple(sorted((i, j)))
        if p in ((3, 4), (4, 5), (5, 6)):
            return 'F'
        if p in ((3, 5), (4, 6)):
            return 'G'
        if p in ((1, 3), (1, 6)):
            return 'J'
    return between[delta(i, j)]


def physical():
    for chords in ((), ((0, 2),), ((0, 2), (3, 5))):
        adj = [{(i+1) % 7, (i-1) % 7} for i in range(7)]
        for i, j in chords:
            adj[i].add(j)
            adj[j].add(i)
        free = [v for v in range(7) if len(adj[v]) == 2]
        for x, y in combinations(free, 2):
            stack = [(x,)]
            prices = set()
            while stack:
                path = stack.pop()
                if path[-1] == y:
                    prices.add(len(path))
                else:
                    for v in adj[path[-1]] - set(path):
                        stack.append(path + (v,))
            assert set(menu[between[delta(x, y)]]) <= prices
            if len(chords) == 2:
                assert prices == (set(menu['E']) if y == 6 else set(range(4, 8)))
            else:
                assert set(menu[turn(bool(chords), x, y)]) <= prices


@lru_cache(None)
def total(word):
    if not word:
        return frozenset((0,))
    return frozenset(u+v for u in total(word[:-1]) for v in menu[word[-1]])


def spectrum(word):
    return total(''.join(sorted(word)))


def hit(word):
    return not spectrum(word).isdisjoint({4, 8, 16, 32, 64, 128})


def six(word):
    assert len(word) == 6
    values = spectrum(word)
    if len(values) == max(values)-min(values)+1:
        return True
    return any(set(range(a, 2*a+6)) <= values for a in values if 2*a+5 <= max(values))


def step(state, x):
    a, w = state
    b = max(0, a+dist[x]-2)
    z = w+x
    if b > 1 or (len(z) == 6 and not six(z)):
        return None
    return b, z[-5:]

@lru_cache(None)
def candidates(w, x):
    ret = []
    for r in range(1, min(len(w)+1, 5)+1):
        for k in range(4):
            if (k == 0 and r == 1) or (k > 0 and r+k != 4):
                continue
            for p in range(1, 7):
                if r <= len(w) and p == dist[w[-r]]:
                    continue
                e = between[delta(0, p)]
                word = e + (w+x)[-r:] + 'E'*k
                if not hit(word):
                    ret.append((r, k, p))
    return tuple(ret)


@lru_cache(None)
def feasible_pair(w, a, b, gap):
    if a[0] == b[0]:
        return False
    if a[0] < b[0]:
        a, b = b, a
    r, k, p = a
    s, j, q = b
    old = dist[w[-s]]
    assert q != old
    inner = w[len(w)-r+1:len(w)-s]
    assert len(inner) == r-s-1
    word = (between[delta(0, p)] + inner + between[delta(q, old)]
            + between[gap] + 'E'*(k+j))
    assert len(word) == r-s+2+k+j
    return not hit(word)


@lru_cache(None)
def returns_possible(state, exits):
    a, w = state
    if not exits:
        return True
    if len(exits) == 1:
        x = exits[0][1]
        if a+dist[x]-2 == 1 and bonus[x] <= 3:
            return True
    rows = [(u, candidates(w, x)) for u, x in exits]
    rows.sort(key=lambda z: len(z[1]))

    def search(placed):
        if len(placed) == len(rows):
            return True
        u, opts = rows[len(placed)]
        for p in opts:
            if all(feasible_pair(w, p, q, delta(u, v)) for v, q in placed):
                if search(placed + [(u, p)]):
                    return True
        return False
    return search([])


def check():
    assert __debug__
    physical()
    start = (0, '')
    todo = [start]
    states = {start}
    transitions = {}
    for state in todo:
        row = transitions[state] = {}
        for x in letters:
            nxt = step(state, x)
            if nxt is not None:
                row[x] = nxt
                if nxt not in states:
                    states.add(nxt)
                    todo.append(nxt)
    print('Reachable states', len(states))
    choices = []
    for chorded, i in arrivals:
        ends = (1, 3, 4, 5, 6) if chorded else range(7)
        choices.append(tuple((j, turn(chorded, i, j)) for j in ends if j != i))
    while True:
        losing = set()
        for state in states:
            ok = {x for x, nxt in transitions[state].items() if nxt in states}
            if 'J' not in ok:
                losing.add(state)
                continue
            for moves in choices:
                allowed = tuple((u, x) for u, x in moves if x in ok)
                if returns_possible(state, allowed):
                    losing.add(state)
                    break
        print('Discard', len(losing))
        if not losing:
            break
        states.difference_update(losing)
    print('Surviving', len(states), 'initial state survives', start in states)
    assert start in states and len(states) == 6127


if __name__ == '__main__':
    check()
