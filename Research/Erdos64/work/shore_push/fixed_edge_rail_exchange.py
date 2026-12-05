"""Test whether changing one physical rail suffices in a fixed four-port cap."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import subprocess

from check_primitive_torso import unpack
from two_marked_edge_lengths import three_connected


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def paths(graph, start, end, forbid):
    """Record actual simple path masks; multiplicity per mask does not affect lengths."""
    reached = set()

    def extend(v, used):
        if v == end:
            reached.add(used)
            return
        for u in vertices(graph[v] & ~(used | forbid)):
            extend(u, used | (1 << u))

    extend(start, 1 << start)
    return reached


def classify(graph, left, right):
    rail_gcd = total_gcd = 0
    all_lengths = set()
    for j in range(2):
        a, b = left
        c, d = right[j], right[1 - j]
        red = paths(graph, a, c, (1 << b) | (1 << d))
        blue = paths(graph, b, d, (1 << a) | (1 << c))
        for fixed, choices in ((red, blue), (blue, red)):
            for stem in fixed:
                sizes = {p.bit_count() - 1 for p in choices if not (p & stem)}
                if sizes:
                    least = min(sizes)
                    all_lengths.update(stem.bit_count() - 1 + size for size in sizes)
                    for size in sizes:
                        rail_gcd = gcd(rail_gcd, size - least)
    assert all_lengths
    least = min(all_lengths)
    for size in all_lengths:
        total_gcd = gcd(total_gcd, size - least)
    return rail_gcd, total_gcd, sorted(all_lengths)


def check(token, totals, examples):
    graph = unpack(token)
    n = len(graph)
    degrees = [g.bit_count() for g in graph]
    low = {v for v, degree in enumerate(degrees) if degree == 2}
    if min(degrees) < 2 or len(low) > 4:
        return
    good = 0
    for extra in combinations(set(range(n)) - low, 4 - len(low)):
        ports = sorted(low | set(extra))
        for i in (1, 2, 3):
            left = (ports[0], ports[i])
            right = tuple(p for p in ports if p not in left)
            if any(graph[u] & (1 << v) for u, v in (left, right)):
                continue
            cap = graph.copy()
            for u, v in (left, right):
                cap[u] |= 1 << v
                cap[v] |= 1 << u
            if not three_connected(cap):
                continue
            good += 1
            rg, tg, lengths = classify(graph, left, right)
            totals[rg, tg] += 1
            if rg not in (1, 2):
                examples.setdefault((rg, tg), (token.decode(), left, right, lengths))
    return good


def catalogues():
    root = Path(__file__).resolve().parents[1] / 'constructions'
    for size in ('', '11', '12', '13', '14', '15'):
        yield 'C4,C8-free ' + (size or 'through 10'), [
            row.split()[1] for row in (root / f'blocks{size}.g6').read_bytes().splitlines()
        ]


def square_free(n):
    if not 4 <= n <= 15:
        raise ValueError('supported orders 4 through 15')
    cmd = ('cd /tmp/codex-erdos64-constructions-nauty && '
           'LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib '
           f'usr/bin/nauty-geng -qcf -d2 {n}')
    data = subprocess.check_output(['wsl', '-d', 'TheoremFactory-Checker', '--', 'sh', '-c', cmd])
    return data.splitlines()


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--catalogues', action='store_true')
    parser.add_argument('--orders', type=int, nargs='*', default=[])
    args = parser.parse_args()
    groups = list(catalogues()) if args.catalogues else []
    groups.extend((f'C4-free {n}', square_free(n)) for n in args.orders)
    for label, data in groups:
        counts, first = Counter(), {}
        used = sum(bool(check(line, counts, first)) for line in data)
        print(label, 'inputs', len(data), 'admitted_graphs', used, 'caps', sum(counts.values()),
              'one_rail_and_global_gcd', sorted(counts.items()), 'first_exceptions', first, flush=True)
