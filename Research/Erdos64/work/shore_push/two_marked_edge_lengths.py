"""Exact length differences on cycles through two disjoint marked edges."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd

from substitution_banks import cycles, readgraphs, sites


def three_connected(graph):
    all_sites = (1 << len(graph)) - 1
    for a, b in combinations(range(len(graph)), 2):
        allowed = all_sites ^ (1 << a) ^ (1 << b)
        reached = allowed & -allowed
        while True:
            expanded = reached
            for u in sites(reached):
                expanded |= graph[u] & allowed
            if expanded == reached:
                break
            reached = expanded
        if reached != allowed:
            return False
    return True


def test(graph):
    edges = [(u, v) for u, row in enumerate(graph) for v in sites(row) if u < v]
    index = {edge: i for i, edge in enumerate(edges)}
    menus = Counter()
    for path in cycles(graph, 0):
        ring = [index[tuple(sorted(edge))] for edge in zip(path, path[1:] + path[:1])]
        for i, j in combinations(sorted(ring), 2):
            menus[i, j] |= 1 << len(path)
    outcomes = Counter()
    first = {}
    for i, j in combinations(range(len(edges)), 2):
        if set(edges[i]).isdisjoint(edges[j]):
            vals = list(sites(menus[i, j]))
            diff = gcd(*(v - vals[0] for v in vals)) if vals else -1
            outcomes[diff] += 1
            if diff not in (1, 2):
                first.setdefault(diff, (edges[i], edges[j], vals))
    return outcomes, first


def run(orders, cubic):
    for n in orders:
        counts, witnesses = Counter(), {}
        graphs = 0
        for token, graph in readgraphs(n, cubic):
            if not three_connected(graph):
                continue
            graphs += 1
            outcomes, found = test(graph)
            counts.update(outcomes)
            for diff, witness in found.items():
                witnesses.setdefault(diff, (token.decode(), witness))
        print(n, graphs, sorted(counts.items()), witnesses, flush=True)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('orders', nargs='+', type=int)
    parser.add_argument('--cubic', action='store_true')
    options = parser.parse_args()
    run(options.orders, options.cubic)
