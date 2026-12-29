"""Exhaustive bare-rail controls for no_raw_branch_power.md.

Rungs are abstract edge identities. Treat a rung marked substantive as
contributing two incidences at each end, for the final-block test only.
"""
from itertools import product
from collections import defaultdict


def test(gaps, block):
    A, B = (0, 0), (1, 0)
    edges = [(A, B, -1), (A, B, 0)]
    heights = [1]
    for turn in gaps:
        if turn & 1:
            new = (0, A[1] + 1)
            edges.append((A, new, None))
            A = new
        if turn & 2:
            new = (1, B[1] + 1)
            edges.append((B, new, None))
            B = new
        edges.append((A, B, len(heights)))
        heights.append(heights[-1] + turn.bit_count())
    adj = defaultdict(list)
    for i,(u,v,t) in enumerate(edges):
        adj[u].append((i,v,t))
        adj[v].append((i,u,t))
    deficiencies = sum(3-len(es) for x,es in adj.items()
                       if len(es) < 3 and not (block and x in {A,B}))
    assert deficiencies <= (0 if block else 1), (gaps,deficiencies)
    assert len(adj) == heights[-1]+1

    cycles = set()
    for start in adj:
        def dfs(x, vs, used):
            for i,y,t in adj[x]:
                if i in used:
                    continue
                if y == start:
                    cycles.add(tuple(sorted(used|{i})))
                elif y > start and y not in vs:
                    dfs(y,vs|{y},used|{i})
        dfs(start,{start},set())
    count = 0
    for cycle in cycles:
        rungs = sorted(edges[i][2] for i in cycle if edges[i][2] is not None)
        assert len(rungs)==2
        i,j = rungs
        if i==-1:
            assert len(cycle)-1 == heights[j]
        else:
            assert len(cycle)-2 == heights[j]-heights[i]
        count += 1
    assert count == (len(heights)+1)*len(heights)//2
    return count


if __name__ == "__main__":
    for mode in (False,True):
        size = witnesses = 0
        for k in range(8):
            for gaps in product((1,2,3),repeat=k):
                if not mode and (not gaps or gaps[-1]==3):
                    continue
                witnesses += test(gaps,mode)
                size += 1
        print("block" if mode else "arm", "endings", size, "simple cycles", witnesses)
