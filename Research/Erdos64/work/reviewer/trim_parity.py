"""Detect full routed kernels and 2-factor parity in a cubic graph plus one edge."""
import itertools
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'parity'))
from parity_search import bits, System


def transpose(rows):
    return [sum(1 << i for i,r in enumerate(rows) if r >> j & 1) for j in range(len(rows))]


def full(rows):
    high = next(i for i,r in enumerate(transpose(rows)) if r.bit_count() == 4)
    system = System(rows, len(rows))
    for omit in [None, *bits(transpose(rows)[high])]:
        syndrome = 0 if omit is None else 1 << omit
        representative = system.particular(syndrome)
        if representative is None:
            continue
        for support in system.coset(representative):
            if not support or (omit is not None and not (support >> high & 1)):
                continue
            if all((r & support).bit_count() - int(i == omit) in (0, 2) for i,r in enumerate(rows)):
                return support, omit


def matching_parity(rows):
    return int(not System(rows, len(rows)).kernel)


def trim_2factors(rows):
    big = next(i for i,r in enumerate(rows) if r.bit_count() == 4)
    answer = []
    for drop in bits(rows[big]):
        trimmed = rows.copy()
        trimmed[big] ^= 1 << drop
        cols = transpose(trimmed)
        if all(c.bit_count() == 3 for c in cols):
            answer.append(matching_parity(trimmed))
            continue
        low = next(j for j,c in enumerate(cols) if c.bit_count() == 2)
        high = next(j for j,c in enumerate(cols) if c.bit_count() == 4)
        verts = [j for j in range(len(rows)) if j not in (low, high)]
        remaining = [sum(1 << k for k,j in enumerate(verts) if r >> j & 1) for r in trimmed]
        total = 0
        for a,b in itertools.combinations(bits(cols[high]), 2):
            total ^= matching_parity([mask for i,mask in enumerate(remaining) if i not in (a,b)])
        answer.append(total)
    return answer


def graph(rows):
    n = len(rows)
    return [[n + j for j in bits(r)] for r in rows] + [list(bits(c)) for c in transpose(rows)]


def cycle(g, k):
    def extend(path):
        if len(path) == k:
            return path if path[0] in g[path[-1]] else None
        for v in g[path[-1]]:
            if v > path[0] and v not in path:
                hit = extend(path + [v])
                if hit:
                    return hit
    return next((p for u in range(len(g)) if (p := extend([u]))), None)


def search():
    for n in range(13, 130):
        for k in range(3, min(n//2 + 1, 18)):
            base = [sum(1 << ((y + i) % n) for i in (0, 1, k)) for y in range(n)]
            if not matching_parity(base):
                continue
            if cycle(graph(base), 4) or cycle(graph(base), 8):
                continue
            for extra in range(2, n):
                if base[0] >> extra & 1:
                    continue
                rows = base.copy()
                rows[0] |= 1 << extra
                if full(rows) or full(transpose(rows)):
                    continue
                g = graph(rows)
                if cycle(g, 4) or cycle(g, 8):
                    continue
                pp = trim_2factors(rows), trim_2factors(transpose(rows))
                print(n, k, extra, pp, 'C16', cycle(g, 16), flush=True)
                assert pp == ([1]*4, [1]*4)
                return


def search_nonadjacent():
    # Replace 0--0 of the base by high_y--0 and 0--high_x.
    for n in range(20, 100):
        for k in range(3, min(n//2 + 1, 17)):
            base = [sum(1 << ((y+i) % n) for i in (0, 1, k)) for y in range(n)]
            if not matching_parity(base) or cycle(graph(base), 4) or cycle(graph(base), 8):
                continue
            for h in range(1, n):
                if base[h] & 1:
                    continue
                for j in range(1, n):
                    if ((base[0] | base[h]) >> j) & 1:
                        continue
                    rows = base.copy()
                    rows[0] ^= (1 << j) | 1
                    rows[h] |= 1
                    if full(rows) or full(transpose(rows)):
                        continue
                    g = graph(rows)
                    if cycle(g, 4) or cycle(g, 8):
                        continue
                    pp = trim_2factors(rows), trim_2factors(transpose(rows))
                    print('nonadjacent', n,k,h,j,pp,'C16',cycle(g,16),flush=True)
                    assert pp == ([1]*4, [1]*4)
                    return


def fixed_example():
    rows = [sum(1 << ((y+i) % 32) for i in (0,1,7)) for y in range(32)]
    rows[0] ^= (1 << 17) | 1
    rows[9] |= 1
    graph_rows = graph(rows)
    low = {v for v,ns in enumerate(graph_rows) if len(ns)==3}
    def connected(vertices):
        seen = {min(vertices)}
        todo = list(seen)
        while todo:
            u = todo.pop()
            for v in graph_rows[u]:
                if v in vertices and v not in seen:
                    todo.append(v)
                    seen.add(v)
        return seen == vertices
    all_vertices = set(range(64))
    assert len(low)==62 and connected(low)
    assert all(connected(all_vertices-{u,v}) for u,v in itertools.combinations(all_vertices,2))
    print('all 2016 two-vertex deletions connected; cubic induced subgraph connected')
    for oriented in (rows,transpose(rows)):
        assert full(oriented) is None and trim_2factors(oriented)==[1]*4
    assert not cycle(graph_rows, 4) and not cycle(graph_rows, 8)
    print('no full kernels, eight odd trims, C16',cycle(graph_rows, 16))


if __name__ == '__main__':
    (fixed_example if 'verify' in sys.argv else search_nonadjacent if 'nonadjacent' in sys.argv else search)()
