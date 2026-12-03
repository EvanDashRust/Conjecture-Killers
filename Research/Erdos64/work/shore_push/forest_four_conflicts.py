"""Enumerate certificate conflicts on the universal nine-site annotated rail."""

from itertools import combinations


def data(b):
    features = []
    n = b + 1
    for i, j in combinations(range(n), 2):
        if j - i in (2, 4, 5) and j - i - 1 <= b - 4:
            features.append((f"c{i}{j}", [(i, j)], [i, j]))
    for i, j, k in combinations(range(n), 3):
        if (j - i, k - j) in ((3,3), (3,4), (4,3)) and k - i - 3 <= b - 4:
            features.append((f"t{i}{j}{k}", [(i,n),(j,n),(n,n+1),(j,n+1),(k,n+1)], [i,j,j,k]))
            n += 2
    graph = [[] for _ in range(n)]
    for i in range(b):
        graph[i].append((i + 1, 0))
        graph[i + 1].append((i, 0))
    for h, (_, edges, _) in enumerate(features):
        for x, y in edges:
            graph[x].append((y, 1 << h))
            graph[y].append((x, 1 << h))
    forbidden = {}
    for root in range(n):
        def dfs(path, mask):
            for w, tag in graph[path[-1]]:
                used = mask | tag
                if w == root and len(path) in (4,8):
                    forbidden.setdefault(used, path.copy())
                elif w > root and w not in path and len(path) < 8:
                    dfs(path + [w], used)
        dfs([root], 0)
    for h, (_, _, fs) in enumerate(features):
        for j, (_, _, gs) in enumerate(features[:h]):
            if (0 in fs and 0 in gs) or (b in fs and b in gs):
                forbidden[(1 << h) | (1 << j)] = []
    return features, forbidden


def check(b, max_arity):
    features, forbidden = data(b)
    minimal = []
    for mask in sorted(forbidden, key=int.bit_count):
        if mask.bit_count() > max_arity:
            break
        if not any(mask & old == old for old in minimal):
            minimal.append(mask)
    active = {i: [j for j, (_, _, feet) in enumerate(features) if i in feet]
              for i in range(b + 1)}
    seen = set()
    feasible = set()
    def grow(mask):
        if mask in seen:
            return
        seen.add(mask)
        if any(mask & bad == bad for bad in minimal):
            return
        missing = [choices for choices in active.values()
                   if not any(mask & (1 << i) for i in choices)]
        if not missing:
            feasible.add(mask)
            return
        for i in min(missing,key=len):
            grow(mask | (1 << i))
    grow(0)
    return len(feasible),len(minimal),len(seen)


if __name__ == '__main__':
    for b in range(4,9):
        for cap in (2,3,4,8):
            n, m, v = check(b, cap)
            print("b", b, "arity", cap, "degree covers", n,
                  "minimal conflicts",m,"checked states",v)
            if n == 0:
                break
