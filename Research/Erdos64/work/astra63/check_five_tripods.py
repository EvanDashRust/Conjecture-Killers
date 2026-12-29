"""Finite direct layout and simultaneous assembly for FiveTripodSwitches.md."""
from itertools import permutations, product
from random import Random
import sys


ROWS = {
    0: ("13211", "12131", "13031", "12311"),
    1: ("13310", "12131", "13031", "12210"),
    2: ("13310", "10221", "13121", "10010"),
}
TWO = {
    0: ("221", "022", "220", "023"),
    1: ("302", "122", "202", "022"),
}
PAIRS = ((), (0, 1), (0, 2), (1, 2))


def layout(word):
    n = len(word)
    if n == 5:
        order = [[(i, r) for i in range(n)] for r in range(3)]
    else:
        order = [[(i, r) for i in range(n) for r in (0,1)], [(i,2) for i in range(n)]]
    terminals = [("tip",i) for i in range(2*len(order))]
    adj = {t: [] for t in terminals}
    active = set()
    costs = [0]*(n*3)

    def edge(x, y, label):
        adj.setdefault(x, []).append((y, label))
        adj.setdefault(y, []).append((x, label))

    for i, j in enumerate(map(int, word)):
        if j:
            a,b = PAIRS[j]
            edge((i,a), (i,b), i+1)
            active.update(((i,a), (i,b)))
            costs[3*i+j-1] += 1
    bits = []
    for r, entries in enumerate(order):
        take = True
        edge(terminals[2*r], entries[0], None)
        row = []
        for i, x in enumerate(entries):
            if x in active:
                take = not take
            if i+1 < len(entries):
                row.append(int(not take))
                costs.append(int(take))
                if take:
                    edge(x, entries[i+1], None)
        assert take
        edge(entries[-1], terminals[2*r+1], None)
        bits.append("".join(map(str,row)))
    assert all(len(adj[v]) == (1 if v in terminals else 2) for v in adj)
    done = set()
    traces, paths = [], []
    for x in terminals:
        if x in done:
            continue
        route = [x]
        done.add(x)
        trace = []
        while True:
            y, record = next(pair for pair in adj[route[-1]] if pair[0] not in done)
            if record is not None:
                trace.append(record)
            done.add(y)
            route.append(y)
            if y in terminals:
                break
        paths.append((x[1],y[1]))
        traces.append("".join(map(str,trace)) or "-")
    assert done == set(adj)
    assert paths == ([(0,2), (1,3), (4,5)] if n == 5 else [(0,2), (1,3)])
    return bits, traces, costs


def table():
    print("| Word | A | B | C | Three traces |")
    print("| --- | --- | --- | --- | --- |")
    for w in sorted(set(sum(ROWS.values(), ()))):
        bits, traces, _ = layout(w)
        print("|", w, "|", " | ".join(bits), "|", " / ".join(traces), "|")


def test_rows():
    checked = 0
    for rows in (ROWS, TWO):
        for role, row in rows.items():
            n = len(row[0])
            i = 2 if n == 5 or role == 0 else 0
            costs = [layout(w)[2] for w in row]
            expected = [0]*len(costs[0])
            expected[3*i:3*i+3] = [1 if role in pair else -1 for pair in PAIRS[1:]]
            assert [a+b-c-d for a,b,c,d in zip(*costs)] == expected
            checked += 1
    return checked


def simple_edges(n, groups):
    # Work on actual exterior contacts and retained linking paths. Every
    # module's internal graph has independently been checked by layout().
    exterior = {(2*i+1, (2*i+2)%(2*n)) for i in range(n)}
    pairing = {(2*i, 2*i+1) for i in range(n)}
    for group in groups:
        def traversal():
            adj = [[] for _ in range(2*n)]
            for i,j in exterior | pairing:
                adj[i].append(j)
                adj[j].append(i)
            assert all(len(v)==2 for v in adj)
            order = [0]
            nxt = adj[0][0]
            while nxt:
                s,t = adj[nxt]
                nxt, prev = (s if t == order[-1] else t), nxt
                order.append(prev)
            assert len(set(order)) == 2*n
            return order
        order = traversal()
        aligned = {}
        for start in group:
            end = start^1
            direction = order[(order.index(start)+1)%(2*n)] == end
            if direction in aligned:
                other = aligned[direction]
                for z in [other, start]:
                    pairing.remove((z&~1, z|1))
                pairing.add((min(other,start),max(other,start)))
                pairing.add((min(other^1,end),max(other^1,end)))
                break
            aligned[direction] = start
        traversal()


def assembly(rng):
    tested = 0
    for order in permutations(range(1,6)):
        seq = (0,)+order
        for flip in product((0,1),repeat=6):
            signed = [2*v+b for v,b in zip(seq,flip)]
            simple_edges(6, [signed[:3],signed[3:]])
            tested += 1
    for _ in range(2000):
        n = 3*rng.randint(1,12)
        signed = [2*v+rng.randrange(2) for v in range(n)]
        rng.shuffle(signed)
        simple_edges(n, [signed[i:i+3] for i in range(0,n,3)])
        tested += 1
    return tested


if __name__ == "__main__":
    assert __debug__
    if "--table" in sys.argv:
        table()
    else:
        print("direct price and support identities", test_rows())
        print("simultaneous assemblies", assembly(Random(41293)))
