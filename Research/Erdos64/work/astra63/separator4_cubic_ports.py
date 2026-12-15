"""Complete small-transfer enumeration in a width-three capped cubic four-pole."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import separator3_physical as three


def exact_three():
    """Keep every exact triple type through length 16, including dominated ones."""
    reps = {}
    while True:
        old = len(reps)
        for ss, slots, E, star in three.instances(list(reps)):
            graph = three.construct([reps[s] for s in ss], slots, E, star)
            state = three.signature(*graph)
            if state is None:
                continue
            for p in permutations(range(3)):
                reps.setdefault(three.relabel(state, p), three.dressed(graph, p))
        if len(reps) == old:
            return reps


def possible_outside(g):
    # Completing the true four sockets by a clique is necessary for embedding
    # inside a three-connected host, even when the real exterior is large.
    for blocked in [()] + [(v,) for v in g] + list(combinations(g, 2)):
        live = set(g) - set(blocked)
        remaining = live.copy()
        while remaining:
            frontier = {min(remaining)}
            visited = set(frontier)
            while frontier:
                frontier = (set.union(*(g[u] for u in frontier)) & live) - visited
                visited.update(frontier)
            if not (visited & set(range(4))):
                return False
            if not blocked and len(visited) < len(g):
                return False
            remaining -= visited
    return True


def pair_menus(g):
    routes = defaultdict(list)
    def extend(start, u, mask, order):
        if start < u < 4:
            routes[start, u].append((mask, order))
        if order < 16:
            for v in g[u]:
                if not (mask >> v & 1):
                    extend(start, v, mask | (1 << v), order + 1)
    for u in range(4):
        extend(u, u, 1 << u, 0)
    paired = []
    for t in (1, 2, 3):
        other = tuple(v for v in (1, 2, 3) if v != t)
        paired.append({a+b for m,a in routes[0,t] for n,b in routes[other]
                       if not m & n and a+b <= 16})
    return tuple(tuple(sorted(paired_set)) for paired_set in paired)


def run():
    reps = exact_three()
    typed = list(reps)
    old = three.read_states()
    dominating = {s: {i for i,t in enumerate(old) for p in permutations(range(3))
                      if three.permits(three.relabel(t,p),s)} for s in typed}
    faces = [tuple(v for v in range(4) if v != omit) for omit in range(4)]
    K4 = list(combinations(range(4), 2))
    by_need = defaultdict(list)
    for count in range(7):
        for edges in combinations(K4, count):
            by_need[tuple(2-sum(v in e for e in edges) for v in range(4))].append(edges)
    sizecounts, records, rules = Counter(), Counter(), Counter()
    for k in (0,1,2):
        for ss in product(typed, repeat=k):
            slots = faces[:k]
            need = tuple(sum(s[0][p.index(v)] for s,p in zip(ss,slots) if v in p)
                         for v in range(4))
            for E in by_need[need]:
                n,edges = three.construct([reps[s] for s in ss],slots,E,True)
                if three.signature(n,edges) is None:
                    continue
                g = {i:set() for i in range(n)}
                for a,b in edges:
                    g[a].add(b)
                    g[b].add(a)
                assert all(len(g[i]) == (2 if i<4 else 3) for i in g)
                # This is checked after cycle screening; no catalogue row is
                # discarded on the basis of a representative's connectivity.
                assert possible_outside(g)
                ids = [dominating[s] for s in ss]
                assert all(len(item) == 1 for item in ids)
                rules[tuple(sorted(next(iter(item)) for item in ids))] += 1
                sizecounts[n] += 1
                rec = tuple(sorted(pair_menus(g)))
                records[rec] += 1
    print("exact triple orientations:", len(typed))
    print("four-port survivor constructions by representative order:", sorted(sizecounts.items()))
    print("pair menu rows:",len(records))
    print("only dominating child rows (zero indexed):", sorted(rules.items()))
    for row,count in sorted(records.items()):
        print(count,row)
    assert len(typed) == 61
    assert sizecounts == {6:3, 8:2}
    assert rules == {(4,):3,(0,1):2}
    assert records == {((), (3,4), (3,4)):3,
                       ((3,4,5), (5,6), (5,6)):2}
    return records


if __name__ == "__main__":
    run()
