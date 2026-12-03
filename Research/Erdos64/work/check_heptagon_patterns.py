from itertools import permutations
from functools import lru_cache
from collections import Counter


def cycles(adj):
    result = []
    for root in range(len(adj)):
        def dfs(path):
            last = path[-1]
            if len(path) > 2 and root in adj[last] and path[1] < path[-1]:
                result.append(path)
            for v in adj[last]:
                if v > root and v not in path:
                    dfs(path + (v,))
        dfs((root,))
    return sorted(result, key=len)


@lru_cache(None)
def bad(dists):
    poss = {0}
    for d in dists:
        poss = {x+y for x in poss for y in (d+1,8-d)}
    return all(x & (x-1) for x in poss)


def search(adj):
    cs = cycles(adj)
    sizes = [len(n) for n in adj]
    ends = [[] for n in adj]
    for cyc in cs:
        turns = [(v, adj[v].index(cyc[i-1]), adj[v].index(cyc[(i+1)%len(cyc)]))
                 for i,v in enumerate(cyc)]
        ends[max(cyc)].append(turns)
    opt = [[(0,)+p for p in permutations(range(1,7),deg-1) if p[0] <= 3] for deg in sizes]
    visited = Counter()
    def recurse(config):
        v = len(config)
        visited[v] += 1
        if v == len(adj):
            return config
        for entry in opt[v]:
            cfg = config+[entry]
            for turns in ends[v]:
                d = [abs(cfg[w][i]-cfg[w][j]) for w,i,j in turns]
                if not bad(tuple(sorted(min(x,7-x) for x in d))):
                    break
            else:
                result = recurse(cfg)
                if result is not None:
                    return result
    return recurse([]), visited


if __name__ == '__main__':
    for n in [4,5,6]:
        adj = [[j for j in range(n) if i != j] for i in range(n)]
        print('K', n, search(adj), flush=True)
