"""Test the physical spread of rooted small weighted cubic networks and their exact mate completions."""

from collections import Counter
from itertools import combinations, product
import json
from heavy_terminal_check import graph


def cycles(adj):
    def walk(start, path, used):
        for v in adj[path[-1]]:
            if v == start and len(path) >= 3 and path[1] < path[-1]:
                yield tuple(path)
            elif v > start and v not in used:
                yield from walk(start, path + [v], used | {v})
    for i in range(len(adj)):
        yield from walk(i, [i], {i})


def expand(n, edges, weights):
    adj = [set() for _ in range(n)]
    for (u, v), w in zip(edges, weights):
        for _ in range(w - 1):
            k = len(adj)
            adj.append({u})
            adj[u].add(k)
            u = k
        adj[u].add(v)
        adj[v].add(u)
    color, stack = {0: 0}, [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v in color:
                if color[v] == color[u]:
                    return None
            else:
                color[v] = 1 - color[u]
                stack.append(v)
    return adj, color


def internal_matchings(adj, color, marks, pairs=()):
    if not marks:
        yield pairs
        return
    u, *others = marks
    for i, v in enumerate(others):
        if color[u] == color[v] and not (adj[u] & adj[v]):
            yield from internal_matchings(adj, color, others[:i]+others[i+1:], pairs + ((u, v),))


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def extendable(adj, pairs, terminals, external_mates):
    # Positive boundary edges at the two terminals, negative at the remaining exposed marks.
    edges = [(u,v) for u, row in enumerate(adj) for v in row if u < v]
    total = len(terminals) - len(external_mates)
    for s in range(1 << (len(adj)-1)):
        split = lambda e: ((s >> e[0]) ^ (s >> e[1])) & 1
        signed = sum((s >> u) & 1 for u in terminals) - sum((s >> u) & 1 for u in external_mates)
        if sum(map(split, pairs)) - sum(map(split, edges)) > min(signed, total - signed):
            return False
    return True


def survey(name, n, base, root):
    edges = [e for e in base if set(e) != set(root)]
    paths = graph(n, edges, root)
    counts = Counter()
    examples = {}
    for weights in product((1,2,3), repeat=len(edges)):
        heavy = [e for e,w in zip(edges, weights) if w == 3]
        comps = []
        for e in heavy:
            joined = set(e)
            used = [c for c in comps if c & joined]
            for c in used:
                joined.update(c)
                comps.remove(c)
            comps.append(joined)
        if any(len(c) > 3 for c in comps):
            continue
        built = expand(n, edges, weights)
        if built is None:
            continue
        adj, color = built
        if any(dyadic(len(c)) for c in cycles(adj)):
            continue
        lengths = sorted({sum(weights[j] for j in p) for p in paths})
        if lengths[-1] >= 2*lengths[0]:
            continue
        counts['narrow'] += 1
        record = {'logical_edges': edges, 'weights': weights, 'terminals':root, 'physical_paths':lengths}
        examples.setdefault('crossing_only',record)
        marks = list(range(n,len(adj)))
        for omitted_count in range(len(marks) % 2, 3, 2):
            for exposed in combinations(marks, omitted_count):
                for pairs in internal_matchings(adj, color, [v for v in marks if v not in exposed]):
                    counts[f'matchings_{omitted_count}'] += 1
                    full = [set(row) for row in adj]
                    mats = {tuple(sorted(e)) for e in pairs}
                    for u,v in pairs:
                        full[u].add(v)
                        full[v].add(u)
                    if any(dyadic(len(c)) and sum(tuple(sorted(e)) in mats for e in zip(c,c[1:]+c[:1])) <= 2 for c in cycles(full)):
                        continue
                    counts[f'local_zero_two_free_{omitted_count}'] += 1
                    if extendable(adj, pairs, root, exposed):
                        counts[f'extendable_{omitted_count}'] += 1
                        examples.setdefault('extendable',{**record, 'mates':pairs,'outside_mates':exposed})
    return {'case':name, 'counts':dict(counts), 'examples':examples}


if __name__ == '__main__':
    k4=list(combinations(range(4),2))
    k33=[(i,j) for i in range(3) for j in range(3,6)]
    prism=[(i,(i+1)%3) for i in range(3)]+[(i+3,(i+1)%3+3) for i in range(3)]+[(i,i+3) for i in range(3)]
    for params in [('K4',4,k4,(0,1)),('K33',6,k33,(0,3)),('prism_end',6,prism,(0,1)),('prism_join',6,prism,(0,3))]:
        print(json.dumps(survey(*params)),flush=True)
