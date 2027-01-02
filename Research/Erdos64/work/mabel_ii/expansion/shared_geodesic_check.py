"""Finite rooted-tree induction and six-position test for shared_geodesic_core.md.

Run Python 3.10+ with python -B shared_geodesic_check.py.
No third-party packages. Use --dual for an independent cycle oracle.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement as pairs
import sys

K = 6
POWERS = (4, 8, 16)
DUAL = "--dual" in sys.argv


# A branch is a direct Q coordinate (int), or an edge leading to the
# common root of a tuple of branches. Unary tuples mark truncated ends.
@lru_cache(None)
def contacts(branch):
    if type(branch) is int:
        return ((branch, 1),)
    return tuple((x, h+1) for t in branch for x, h in contacts(t))


@lru_cache(None)
def translated(branch, delta):
    if type(branch) is int:
        return branch + delta
    return tuple(sorted((translated(t, delta) for t in branch), key=repr))


def trim(t, k):
    if type(t) is int or len(t) == 1:
        return t
    direct = [x for x in t if type(x) is int]
    if len(direct) != 1:
        return t
    if k == 1:
        return tuple(direct)
    other = next(u for u in t if type(u) is tuple)
    return direct[0], trim(other, k-1)


def forks(t):
    if type(t) is int:
        return 0
    return int(all(type(a) is tuple for a in t)) + sum(map(forks, t))


def physical(row, common=False, closing=False):
    """Private open trees, with equality only at actual Q coordinates.
    Returns the graph and list of rail edges. Root keys are one-element
    tuples. Longer tuples encode disjoint ordinary descendant addresses.
    """
    G = defaultdict(set)
    rail = []

    def edge(a, b):
        assert a != b and b not in G[a]
        G[a].add(b)
        G[b].add(a)

    def place(t, root, index):
        if type(t) is int:
            edge(root, t)
            return
        w = root + (index,)
        edge(root, w)
        for j, part in enumerate(t):
            place(part, w, j)

    for i, branch in enumerate(row):
        if common:
            place(branch, (0,), i)
        else:
            place(branch, (i,), 0)
            if i:
                rail.append(((i-1,), (i,)))
    if closing:
        assert not common and len(row) >= 3
        rail.append(((0,), (len(row)-1,)))
    for a, b in rail:
        edge(a, b)
    labels = [v for v in G if type(v) is int]
    for a in range(min(labels), max(labels)):
        edge(a, a+1)
    return G, rail


def cycle_dfs(G, a, b):
    """Test a specified edge by simple extensions."""
    used = {a, b}

    def go(v):
        if len(used) in POWERS and a in G[v]:
            return True
        if len(used) == max(POWERS):
            return False
        for u in G[v]:
            if u in used:
                continue
            used.add(u)
            if go(u):
                return True
            used.remove(u)
        return False

    return go(b)


def cycle_halves(G, a, b):
    """Independent meet-in-the-middle check for cycles through edge ab."""
    vertices = {v: 1 << i for i,v in enumerate(G)}
    for power in POWERS:
        ends = defaultdict(list)
        for start, target, length in ((a, b, power//2), (b, a, power//2-1)):
            layer = [(start, vertices[start])]
            for _ in range(length):
                layer = [(v, mask | vertices[v]) for u,mask in layer
                         for v in G[u] if v != target and not mask & vertices[v]]
            if start == a:
                for v,mask in layer:
                    ends[v].append(mask ^ vertices[v])
            elif any(not other & mask for v,mask in layer for other in ends[v]):
                return True
    return False


def has_cycle(G, test_edges):
    for a,b in test_edges:
        found = cycle_dfs(G, a, b)
        if DUAL:
            assert found == cycle_halves(G, a, b)
        if found:
            return True
    return False


@lru_cache(None)
def pair_allowed(t, u, distance=0):
    if distance == 0 and type(t) is int and t == u:
        return False
    for x,a in contacts(t):
        for y,b in contacts(u):
            price = a + b + distance
            if abs(x-y) > price or abs(x-y) + price in POWERS:
                return False
    return True


def joint_ok(row):
    for i,t in enumerate(row):
        if any(not pair_allowed(t, u) for u in row[:i]):
            return False
    G, _ = physical(row, common=True)
    return not has_cycle(G, [((0,), w) for w in G[(0,)]])


def children(A, B):
    t, a, b = A
    u, c, d = B
    for j in range(a-d, b-c+1):
        v = translated(u, j)
        if not joint_ok((t, v)):
            continue
        # No branch containing a fork admits a direct sibling.
        assert not (type(t) is int and forks(v))
        assert not (type(v) is int and forks(t))
        kept = trim((t, v), K)
        assert forks(kept) == forks((t, v))
        offset = min(x for x,_ in contacts(kept))
        left = max(a, c+j) - 1 - offset
        right = min(b, d+j) + 1 - offset
        yield translated(kept, -offset), left, right


def tree_states():
    fresh = {(0, -1, 1)}
    old = set()
    layers = []
    trials = 0
    while fresh:
        layers.append(len(fresh))
        for t,a,b in fresh:
            # The root has two different direct labels 0 and 1, so its
            # potential lies in [0,1]. Test every compatible placement.
            for j in range(-b, 2-a):
                trials += 1
                assert not joint_ok((0, 1, translated(t, j)))
        all_states = fresh | old
        fresh = {w for A,B in pairs(sorted(all_states, key=repr), 2)
                 if A not in old or B not in old for w in children(A, B)}
        fresh -= all_states
        old = all_states
    assert len(old) == 80
    assert max(forks(t) for t,_,_ in old) == 2
    assert max(min(h for _,h in contacts(t)) for t,_,_ in old) == 3
    print("Root states", len(old), "layers", layers, "leaf trials", trials)
    print("Maximum forks 2 and nearest retained contact at most 3")
    return sorted(old, key=repr)


def shift_row(row):
    shift = row[0][1]
    return tuple((i, s-shift) for i,s in row)


def profiles(S):
    @lru_cache(None)
    def offsets(i, j, h):
        t, a, b = S[i]
        u, c, d = S[j]
        return frozenset(e for e in range(a-d-h, b-c+h+1)
                         if pair_allowed(t, translated(u,e), h))

    def graph(word, closing=False):
        return physical([translated(S[i][0], s) for i,s in word], closing=closing)

    def closes(word):
        n = len(word)
        for p,(i,s) in enumerate(word):
            for q,(j,t) in enumerate(word[:p]):
                if s-t not in offsets(j,i,n-p+q):
                    return False
        G, rail = graph(word, closing=True)
        return not has_cycle(G, rail[-1:])

    rows = {((i,0),) for i in range(len(S))}
    counts = [len(rows)]
    adj = {i: [(j,r) for j in range(len(S)) for r in offsets(i,j,1)]
           for i in range(len(S))}
    for n in range(2, 7):
        new = set()
        for row in rows:
            a, _ = row[0]
            b, t = row[-1]
            for j, e in adj[b]:
                y = e + t
                if y not in offsets(a, j, n-1):
                    continue
                word = row + ((j, y),)
                if shift_row(word[1:]) not in rows:
                    continue
                G, rail = graph(word)
                if has_cycle(G, {rail[0], rail[-1]}):
                    continue
                new.add(word)
        rows = new
        counts.append(len(rows))
        if n in (3,5):
            assert not any(closes(w) for w in rows)
    assert counts == [80,320,332,362,328,308]
    assert all(S[w[p][0]][0] == 0 for w in rows for p in (2,3))
    print("Linear station words", counts, "central two always direct")
    print("No triangle or pentagon of decorated stations")
    return rows


def stabilize(rows,S):
    words = {tuple(b-a for (_,a),(_,b) in zip(row,row[1:]))
             for row in rows if all(S[i][0] == 0 for i,_ in row)}
    sizes = [len(words)]
    for _ in range(3):
        left = {w[:-1] for w in words}
        right = {w[1:] for w in words}
        words = {w for w in words if w[1:] in left and w[:-1] in right}
        sizes.append(len(words))
    assert words == {(a,0,a,0,a) for a in (-2,2)} | {(0,a,0,a,0) for a in (-2,2)}
    print("Direct difference words", sizes, "last", sorted(words))


if __name__ == "__main__":
    states = tree_states()
    stabilize(profiles(states), states)
