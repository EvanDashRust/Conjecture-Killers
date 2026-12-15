"""Trace the physical guard, disposal and unit-middle tripod identities."""
from itertools import combinations, permutations


def trace(rails, rungs):
    edges = set()

    def join(a, b):
        assert a != b
        edges.add(frozenset((a, b)))

    for rail in rails:
        keep = True
        tips = set(rail) & {v for pair in rungs for v in pair}
        for a, b in zip(rail, rail[1:]):
            if a in tips:
                keep = not keep
            if keep:
                join(a, b)
    for a, b in rungs:
        join(a, b)
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    used = set()
    paths = []
    for rail in rails:
        path = [rail[0]]
        while len(path) == 1 or len(adj[path[-1]]) > 1:
            options = [v for v in adj[path[-1]] if len(path) < 2 or v != path[-2]]
            assert len(options) == 1
            assert options[0] not in path
            path.append(options[0])
        assert path[-1] == rail[-1]
        assert used.isdisjoint(path)
        used.update(path)
        paths.append(path)
    assert sum(len(p) - 1 for p in paths) == len(edges)
    return paths


def trial():
    ranks = (3, 11, 1, 13, 7, 6, 5, 12, 10, 9, 8, 2, 4)
    p = [('p', x) for x in range(43)]
    q = [('q', y) for y in range(43)]
    r = [(p[3*i], q[3*j]) for i, j in enumerate(ranks, start=1)]
    def used(indices):
        return trace((p, q), [r[v-1] for v in indices])
    inside = set(p[16:21])
    excluded = []
    for k in (8, 10):
        paths = used([5, 7, k, k+1])
        missed = set(p) - set(paths[0]) - set(paths[1])
        assert inside <= missed
        excluded.append(missed)
    assert excluded[0] & excluded[1] == inside
    checks = 0
    for pivot in (5, 6, 7):
        for frame in ((1,3,12),(1,12,13),(2,4,8),(2,8,9)):
            used([*frame,pivot])
            checks += 1
    # Positions 8,9 carry ranks 12,10 in the reflected right guard.
    return checks


def physical_tripods():
    checked = 0
    for arrival in permutations(range(5)):
        a, b, c = next(t for t in combinations(range(5), 3)
                       if (arrival[t[0]] < arrival[t[1]] < arrival[t[2]]
                           or arrival[t[0]] > arrival[t[1]] > arrival[t[2]]))
        # x and z on the receiving rail have the order of the outer sources
        # after choosing its orientation; the omitted interval is a separate path.
        left, middle, right = [arrival[t] for t in (a,b,c)]
        step = 1 if left < right else -1
        line = lambda i,j: [('q',v) for v in range(i,j+step,step)]
        old = line(left,right)
        one = [('q',left)]+[('p',i) for i in range(a,b+1)]+line(middle,right)
        two = line(left,middle)+[('p',i) for i in range(b,c+1)]+[('q',right)]
        both = [('q',left)]+[('p',i) for i in range(a,c+1)]+[('q',right)]
        for path in (old,one,two,both):
            assert path[0] == old[0] and path[-1] == old[-1]
            assert len(set(path)) == len(path)
            for (s,i),(t,j) in zip(path,path[1:]):
                assert (s == t and abs(i-j) == 1 or
                        s == 'p' and t == 'q' and arrival[i] == j or
                        s == 'q' and t == 'p' and arrival[j] == i)
        assert len(one)+len(two)-len(old)-len(both) == 2
        checked += 1
    return checked


if __name__ == "__main__":
    print("guard switches:",trial(),"; tripod orders:",physical_tripods())
