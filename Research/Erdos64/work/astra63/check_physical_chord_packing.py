"""Finite controls on the vertex deletion argument, using only the standard library."""
from itertools import product
from collections import Counter


def charges():
    counted = 0
    for t in range(20):
        for b in range(t+1):
            for lost in range(12):
                available = 2*(t-1)+lost
                assert available+2 >= 2*t
                if 3*t-b+lost >= 3:
                    assert available >= b+int(t == 0)
                counted += 1
    for t, lost in [(0, 2), (1, 0)]:
        assert 2*(t-1)+lost == 0
    print("local split costs", counted)


def canonical_marks(prefix, count, target):
    if len(prefix) == target:
        yield prefix
        return
    for v in range(count+1):
        if prefix.count(v) < 2:
            yield from canonical_marks(prefix+(v,), max(count, v+1), target)


def obstruction(word):
    # Each path vertex is incident to the indicated W label, each used at most twice.
    # If positions four apart see different labels, there is an actual 6-edge path.
    for j in range(4, len(word)):
        if word[j] != word[j-4]:
            return True
    return False


def cycle_or_path(h, word, matching):
    # H path vertices, joint z, W labels, no site of T.
    z = h
    start = h+1
    size = h+max(word)+2
    adj = [set() for _ in range(size)]

    def add(a, b):
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)

    for x in range(h):
        add(x, x+1)
        add(x, start+word[x])
    add(z, 0)
    for a, b in matching:
        add(start+a, start+b)
    assert all(len(adj[v]) == (3 if v < h else 2) for v in range(size))

    for v in range(start, size):
        todo = [(v,)]
        while todo:
            p = todo.pop()
            d = len(p)-1
            if d in (2, 6, 14) and p[-1] >= start:
                return "power via hub"
            if d+1 in (4, 8, 16) and p[-1] in adj[v]:
                return "power cycle"
            if d >= 3 and p[-1] in adj[v]:
                if any(adj[x] & set(p[i+2:]) for i, x in enumerate(p[1:-2], 1)):
                    return "chord"
            todo.extend(p+(w,) for w in adj[p[-1]]-set(p))
    if h+1 in (4, 8):
        return "power cycle"
    return "survivor"


def pairings(singles):
    if not singles:
        yield ()
    for i in range(1, len(singles)):
        for rest in pairings(singles[1:i]+singles[i+1:]):
            yield ((singles[0], singles[i]),)+rest


def main():
    charges()
    outcomes = Counter()
    for h in range(2, 10):
        for word in canonical_marks((), 0, h):
            if obstruction(word):
                outcomes["six along high path"] += 1
                continue
            assert h <= 8
            freq = Counter(word)
            unpaired = [x for x, t in freq.items() if t == 1]
            for pairs in pairings(unpaired):
                result = cycle_or_path(h, word, pairs)
                if result == "survivor":
                    assert len(freq) >= 3
                    assert h+len(freq)+2 <= 18
                outcomes[result] += 1
    for key, value in sorted(outcomes.items()):
        print(key, value)


if __name__ == "__main__":
    main()
