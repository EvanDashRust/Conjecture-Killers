"""Check exact terminal matchings and all cycles of a local tree-repair instance."""
from collections import Counter, defaultdict
from itertools import combinations

# Edges are two-character strings.  Every name denotes one vertex.
ports = "abcde"
# Lower-case internal letters and digits are cubic.  The capital leaves
# on the old side represent other highs with one contact each here.
old = """au bu uz zv vc vd ex xp xq pa qb ey yr ys rc sd
         z0 01 12 23 34 45 5p qr 0A 1B 2C 3D 4E 5F sG""".split()
new = "au bu uz zv vc vd ez".split()
sites = set("uvzxpqyrs012345")
high = set(ports + "ABCDEFG")
new_sites = set("uzv")


def graph(edges):
    adj = defaultdict(set)
    for x, y in edges:
        assert x != y and x not in adj[y]
        adj[x].add(y)
        adj[y].add(x)
    return adj


def cycle_counts(adj):
    # Start at the unique minimum vertex, choose one orientation.
    counts = Counter()
    def walk(path):
        for y in adj[path[-1]]:
            if y == path[0] and len(path) >= 3 and path[1] < path[-1]:
                counts[len(path)] += 1
            elif y > path[0] and y not in path:
                walk(path + y)
    for x in adj:
        walk(x)
    return dict(sorted(counts.items()))


def terminal_paths(adj, internal):
    paths = []
    def walk(path):
        for y in adj[path[-1]]:
            if y in internal and y not in path:
                walk(path + y)
            elif y in ports and y > path[0] and len(path) >= 2:
                paths.append(path + y)
    for a in ports:
        walk(a)
    return sorted(paths)


def matching_families(paths):
    answer = {}
    for size in (1, 2):  # at most floor(5/2) disjoint paths
        for family in combinations(paths, size):
            if sum(map(len, family)) != len(set("".join(family))):
                continue
            pattern = tuple(sorted((p[0] + p[-1], len(p) - 1) for p in family))
            answer.setdefault(pattern, family)
    return answer


def check():
    left, right = graph(old), graph(new)
    assert set(left) == sites | high and set(right) == new_sites | set(ports)
    assert all(len(left[x]) == 3 for x in sites)
    assert all(len(right[x]) == 3 for x in new_sites)
    assert all(len(left[x]) == 2 and len(right[x]) == 1 for x in ports)
    assert all(len(left[x]) == 1 for x in high - set(ports))
    assert len(old) - sum(len(left[x]) for x in high) == len(sites) - 1
    reached = {"u"}
    for _ in range(len(sites)):
        reached |= {y for x in reached for y in left[x] if y in sites}
    assert reached == sites
    print("Old cubic tree order", len(sites), "new cubic tree order", len(new_sites))
    projection = sorted("".join(sorted(left[x] & high)) for x in sites if len(left[x] & high) == 2)
    assert projection == ["Gd", "ab", "cd"]
    print("Old two-contact projection", projection)
    cycles = cycle_counts(left)
    assert not any((k & (k - 1)) == 0 for k in cycles)
    assert not cycle_counts(right)
    print("Old local cycle counts", cycles)
    orig = matching_families(terminal_paths(left, sites))
    need = matching_families(terminal_paths(right, new_sites))
    assert need.keys() <= orig.keys()
    assert len(need) == 15
    for req, paths in sorted(need.items()):
        print(" ".join(paths), "->", " ".join(orig[req]))
    print(len(need), "nonempty disjoint terminal path families checked")


if __name__ == "__main__":
    check()
