"""Test simultaneous triangle and path contractions on small cubic graphs."""
from itertools import combinations, product
from collections import Counter
from random import Random
from weighted_circumference_replay import make_graph, cycles, components, edge


def power(n):
    return n >= 4 and n & (n-1) == 0


def path_parts(graph, marked):
    unseen = set(graph) - marked
    parts = []
    for part in components(unseen, graph):
        ends = [x for x in part if len(graph[x] & part) <= 1]
        if not ends or max(len(graph[x] & part) for x in part) > 2:
            return None
        path = [min(ends)]
        while (more := (graph[path[-1]] & part) - set(path)):
            path.append(more.pop())
        parts.append(path)
    return sorted(parts)


def quotient(graph, marked, parts, phases):
    groups = [(x,) for x in sorted(marked)]
    for path, phase in zip(parts, phases):
        if phase:
            groups.append((path[0],))
        groups.extend(tuple(path[i:i+2]) for i in range(phase, len(path), 2))
    pos = {x: i for i, g in enumerate(groups) for x in g}
    neighbors = {i: set() for i in range(len(groups))}
    end = {}
    for x in graph:
        for y in graph[x]:
            a, b = pos[x], pos[y]
            if a == b:
                continue
            if (a, b) in end:
                return None
            neighbors[a].add(b)
            end[a, b] = x
    return groups, neighbors, end


def diagnose(graph, marked):
    parts = path_parts(graph, marked)
    if parts is None or not marked:
        return None
    # A paired path site adjacent to the same marked site makes an actual C4.
    for path in parts:
        for u, v in zip(path, path[1:]):
            if graph[u] & graph[v] & marked:
                return "local_square", None
    # Test whether *some* allowed phase and dyadic donor cycle doubles.
    trials = []
    for phase in product(*[((0, 1) if len(p) > 1 else (0,)) for p in parts]):
        info = quotient(graph, marked, parts, phase)
        assert info is not None
        groups, adj, end = info
        fail = []
        for cyc in cycles(adj):
            if not power(len(cyc)):
                continue
            m = sum(groups[x][0] in marked for x in cyc)
            hit = sum(end[x, cyc[i-1]] != end[x, cyc[(i+1) % len(cyc)]]
                      for i, x in enumerate(cyc) if groups[x][0] not in marked)
            zero = len(cyc)-m-hit
            if zero <= m:
                return "doubled", None
            fail.append((list(cyc), zero, m))
        trials.append((phase, fail))
    # Enumerate independent original quotient cycles and physical interval.
    native = []
    for c in cycles(graph):
        m = len(set(c) & marked)
        for d in (1 << j for j in range(2, (len(graph)+2*len(marked)).bit_length())):
            if len(c)+m <= d <= len(c)+2*m:
                native.append((list(c),m,d))
    return "donor_failure", {"phases": trials, "native": native}


def random_cubic(n, rng):
    while True:
        stubs = list(range(n))*3
        rng.shuffle(stubs)
        es = [edge(a,b) for a,b in zip(stubs[::2],stubs[1::2])]
        if any(a == b for a,b in es) or len(set(es)) < len(es):
            continue
        graph = make_graph(n, es)
        if all(len(list(components(set(graph)-{x,y},graph))) == 1
               for x,y in combinations(graph,2)):
            return graph


def experiment():
    rng = Random(640021)
    counts = Counter()
    for n in (4,6,8,10,12,14,16):
        for instance in range(1 if n == 4 else 24):
            g = random_cubic(n,rng)
            marks = (set(j for j in g if mask >> j & 1) for mask in range(1,1<<n)) if n<=8 else (
                {j for j in g if rng.randrange(4) < 2} for _ in range(64))
            for s in marks:
                result = diagnose(g,s)
                if result is None:
                    continue
                case, cert = result
                counts[case] += 1
                if cert is not None:
                    print("first failure", n, instance, sorted(k for x in g for y in g[x] if x<y for k in [(x,y)]), sorted(s),cert)
                    print("counts through stop",dict(counts))
                    return
    print("no donor failure in specified trials",dict(counts))


if __name__ == "__main__":
    experiment()
