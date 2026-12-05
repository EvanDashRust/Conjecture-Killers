"""All short connected three-socket completions for the triangle-side bridge test."""
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'reviewer'))
from two_defects import has_cycle
from balanced40 import spectrum

PAIRS = ((0, 1), (0, 2), (1, 2))
OLD = ({4, 5, 6}, {4, 5, 6, 7}, {4, 5, 6, 7})


def canonical(graph):
    classes = defaultdict(list)
    for v, mask in enumerate(graph):
        signature = sorted(graph[i].bit_count() for i in range(len(graph)) if mask >> i & 1)
        classes[tuple(signature)].append(v)
    best = None
    for parts in product(*(permutations(classes[k]) for k in sorted(classes))):
        order = [v for part in parts for v in part]
        code = tuple(sum((1 << i) for i, u in enumerate(order) if graph[v] >> u & 1)
                     for v in order)
        if best is None or code < best:
            best = code
    return best


def augment(parents):
    result = set()
    for graph in parents:
        n = len(graph)
        collisions = [((1 << i) | (1 << j)) for i in range(n) for j in range(i)
                      if graph[i] & graph[j]]
        for mask in range(1, 1 << n):
            if any(mask & p == p for p in collisions):
                continue
            extension = tuple(v | ((1 << n) if mask >> i & 1 else 0)
                              for i, v in enumerate(graph)) + (mask,)
            result.add(canonical(extension))
    return result


def signatures(limit=8, allow_boundary_edges=False):
    examples = {}
    hosts = {(0,)}
    for n in range(2, limit+1):
        hosts = augment(hosts)
        if n < 3:
            continue
        for graph in hosts:
            if n >= 8 and has_cycle(graph, 8):
                continue
            for ports in permutations(range(n), 3):
                if not allow_boundary_edges and any(graph[ports[i]] >> ports[j] & 1 for i, j in PAIRS):
                    continue
                others = [mask.bit_count() for v, mask in enumerate(graph) if v not in ports]
                if sum(d < 3 for d in others) > 1:
                    continue
                menus = tuple(tuple(spectrum(graph, ports[i], ports[j])) for i, j in PAIRS)
                examples.setdefault(menus, (graph, ports))
    return examples


def classify():
    data = signatures()
    by_gap = defaultdict(set)
    for menus in data:
        extra = tuple((i, x) for i in range(3) for x in menus[i] if x not in OLD[i])
        by_gap[len(extra)].add(extra)
    print('distinct actual cap menus', len(data), 'minimum new pair/lengths', min(by_gap))
    for n in sorted(by_gap)[:2]:
        print('new signatures', n, 'types', len(by_gap[n]))
        for gap in sorted(by_gap[n])[:16]:
            print(gap)
    return data


if __name__ == '__main__':
    classify()
