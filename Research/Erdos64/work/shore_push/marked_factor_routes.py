"""Count simple two-mate cycles with bounded excursions from a selected factor."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent
GROUP = {1: "a", 2: "a", 4: "b", 7: "b", 5: "c", 6: "c", 3: "f"}


def factor_data(active, rows, labels, mates, sockets, omitted):
    links = {y: sorted(active.intersection(rows[y])) for y in range(2, len(rows))}
    adj = {x: [] for x in active}
    for y, (u, v) in links.items():
        if GROUP[labels[y]] != omitted:
            adj[u].append((v, y))
            adj[v].append((u, y))
    seen, result = set(), []
    for x, neighbors in adj.items():
        if x in seen or not neighbors:
            continue
        sites, mids = [x], []
        prev, cur = None, x
        while True:
            assert len(adj[cur]) == 2
            nxt, edge = next(p for p in adj[cur] if p[1] != prev)
            mids.append(edge)
            if nxt == x:
                break
            sites.append(nxt)
            prev, cur = edge, nxt
        assert not seen.intersection(sites)
        seen.update(sites)
        result.append(dict(size=len(sites), tips=sorted(set(sites).intersection(mates)),
                           sockets=sorted(set(mids).intersection(sockets))))
    return result


def explore(data, reverse, limit):
    cols = data["cols"]
    size = len(cols)
    xl, yl = data["xlabels"], data["ylabels"]
    if reverse:
        cols = [[x for x, ys in enumerate(cols) if y in ys] for y in range(size)]
        xl, yl = yl, xl
    rows = [[x for x, ys in enumerate(cols) if y in ys] for y in range(size)]
    sockets = set(cols[0] + cols[1])
    active = {x for x in range(3, size) if GROUP[xl[x]] in ("a", "c")}
    tips = [next(iter(active.intersection(rows[y]))) for y in (0, 1)]
    base = [[] for _ in range(2*size)]
    def link(adj, u, v):
        adj[u].append(v)
        adj[v].append(u)
    for x in active:
        for y in cols[x]:
            link(base, x, y+size)
    link(base, 0, 1)
    records = []
    for omitted in ("a", "b", "c"):
        rings = factor_data(active, rows, yl, tips, sockets, omitted)
        cases = []
        for g, h in product(cols[0], cols[1]):
            adj = [vs.copy() for vs in base]
            link(adj, 0, size+g)
            link(adj, 1, size+h)
            counts, first = Counter(), {}
            def visit(u, used, seq, weight):
                if u == size+1:
                    if 0 in seq:
                        counts[(weight, len(seq))] += 1
                        if len(seq) & (len(seq)-1) == 0:
                            first.setdefault(weight, seq.copy())
                    return
                for v in adj[u]:
                    if used >> v & 1:
                        continue
                    increment = v >= size+2 and GROUP[yl[v-size]] == omitted
                    if weight+increment > limit:
                        continue
                    seq.append(v)
                    visit(v, used | (1 << v), seq, weight+increment)
                    seq.pop()
            visit(size, 1 << size, [size], 0)
            for seq in first.values():
                assert len(set(seq)) == len(seq)
                edges = {tuple(sorted((u,v))) for u,v in zip(seq,seq[1:]+seq[:1])}
                assert {(0,1),(size,size+1)} <= edges
                assert all((u,v) in {(0,1),(size,size+1)} or
                           u<size<=v and v-size in cols[u] for u,v in edges)
            if reverse:
                first = {a: [(x+size)%(2*size) for x in seq] for a,seq in first.items()}
            cases.append(dict(sockets=[g,h], labels=[yl[g],yl[h]],
                              counts=[[a,b,n] for (a,b),n in sorted(counts.items())],
                              witnesses=first))
        records.append(dict(omitted=omitted, rings=rings, cases=cases))
    return records


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("sources", nargs="+")
    ap.add_argument("--limit", type=int, default=2)
    args = ap.parse_args()
    for name in args.sources:
        d = json.loads((HERE/name).read_text())
        print(json.dumps(dict(source=name, limit=args.limit,
                              directions=[explore(d, r, args.limit) for r in (False, True)])),
              flush=True)
