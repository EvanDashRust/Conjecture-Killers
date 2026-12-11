"""A small physical check for isometric_gaps.md, using only Python's standard library."""
from collections import deque
from itertools import combinations


def control(L):
    edges = {tuple(sorted(e)) for e in [(0, 2), (0, 3), (1, 3)]}
    n = 4
    for u in range(3):
        vertices = [u] + list(range(n, n+L-1)) + [u+1]
        n += L-1
        edges.update(tuple(sorted(e)) for e in zip(vertices, vertices[1:]))
    adj = [set() for _ in range(n)]
    for i,j in edges:
        adj[i].add(j)
        adj[j].add(i)

    def paths(x, y):
        queue = [(x,)]
        while queue:
            p = queue.pop()
            if p[-1] == y:
                yield p
            else:
                queue.extend(p+(z,) for z in adj[p[-1]] if z not in p)

    def edge_set(p):
        return frozenset(tuple(sorted(e)) for e in zip(p,p[1:]))

    cycles = {}
    for i,j in edges:
        for p in paths(i,j):
            if len(p)>2:
                cycles[edge_set(p+(i,))]=p

    distances=[]
    for i in range(n):
        d={i:0}
        q=deque([i])
        while q:
            j=q.popleft()
            for v in adj[j]:
                if v not in d:
                    q.append(v)
                    d[v]=d[j]+1
        distances.append(d)

    iso={es for es,p in cycles.items()
         if all(distances[p[i]][p[j]]==min(j-i,len(p)-j+i)
                for i,j in combinations(range(len(p)),2))}
    returns={edge_set(p) for p in paths(0,3)}
    pmax=max(returns,key=len)
    assert sorted(map(len,returns))==[1,L+1,L+1,L+2,3*L]
    assert not any((pmax ^ p) in iso for p in returns)
    assert sorted(map(len,iso))==[L+2,L+2,L+3]
    assert len(cycles)==7 and all(len(p)&(len(p)-1) for p in cycles)
    print("L",L,"order",n,"path lengths",sorted(map(len,returns)),
          "isometric cycles",sorted(map(len,iso)),"no global flip from longest")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for L in [4,8,16,32]:
        control(L)
