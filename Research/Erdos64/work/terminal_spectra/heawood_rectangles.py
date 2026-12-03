"""Enumerate the C6/C6 dumbbells of physical commutator length 32 in the Heawood graph."""
from itertools import combinations
from pathlib import Path
import json
from punctured_heawood import base_cycles

HERE = Path(__file__).resolve().parent


def configurations():
    edges, eight = base_cycles()
    adj = {i: set() for i in range(1, 15)}
    for i,j in edges:
        adj[i].add(j)
        adj[j].add(i)
    def circuits(length):
        result = []
        def walk(path):
            if len(path) == length:
                if path[0] in adj[path[-1]] and path[1] < path[-1]:
                    result.append(path)
                return
            for v in sorted(adj[path[-1]]):
                if v>path[0] and v not in path:
                    walk(path+[v])
        for v in adj:
            walk([v])
        return result
    parent={1:None}
    queue=[1]
    for p in queue:
        for n in sorted(adj[p]):
            if n not in parent:
                parent[n]=p
                queue.append(n)
    chords=[e for e in edges if e[0]!=parent[e[1]] and e[1]!=parent[e[0]]]
    def vector(ring):
        v=[0]*len(chords)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            e=tuple(sorted((a,b)))
            if e in chords:
                v[chords.index(e)] += 1 if a<b else -1
        return v
    six=circuits(6)
    rectangles=[]
    # Two cycles joined by a stem of length h yield commutator length 2(a+b+2h).
    cycles=six+list(eight.values())+circuits(10)
    for i,j in combinations(range(len(cycles)),2):
        x,y=cycles[i],cycles[j]
        if set(x)&set(y):
            continue
        h=(16-len(x)-len(y))//2
        for u in x:
            for v in y:
                if h==1 and v in adj[u]:
                    rectangles.append([i,j,[u,v]])
                if h==2:
                    for mid in sorted(adj[u]&adj[v]-set(x)-set(y)):
                        if mid not in x and mid not in y:
                            rectangles.append([i,j,[u,mid,v]])
    return dict(chords=chords, cycles=cycles, vectors=[vector(c) for c in cycles],
                configurations=rectangles)


if __name__ == '__main__':
    result=configurations()
    print('cycle types', {n:sum(len(r)==n for r in result['cycles']) for n in (6,8,10)})
    print('rectangles', len(result['configurations']),
          'distinct pairs', len({(i,j) for i,j,_ in result['configurations']}))
    (HERE/'heawood_rectangles.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
