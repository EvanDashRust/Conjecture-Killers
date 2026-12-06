"""Literal local controls for sharpness of the radius-two coefficient."""
from collections import Counter
from itertools import combinations

def host(t):
    graph={}
    def add(u,v):
        assert u!=v and v not in graph.get(u,())
        graph.setdefault(u,set()).add(v)
        graph.setdefault(v,set()).add(u)
    for i in range(4*t):
        label,active,inactive=('L',i),('A',i),('C',i)
        add(('R',0),label)
        add(label,active);add(label,inactive)
        add(inactive,('I',i))
        add(inactive,('H',(i%4)//2))
        if i%4 in (0,3):
            add(active,('T',i))
        if i%4:
            add(('A',i-1),active)
    return graph

def short_cycles(graph):
    counts=Counter()
    for s in graph:
        def walk(path):
            for v in graph[path[-1]]:
                if v==s and len(path)>=3 and path[1]<path[-1]:
                    counts[len(path)]+=1
                if v>s and v not in path and len(path)<8:
                    walk([*path,v])
        walk([s])
    return counts

if __name__=='__main__':
    for t in range(1,7):
        graph=host(t);m=4*t
        counts=short_cycles(graph)
        assert all(counts[k]==0 for k in (3,4,8))
        assert len(graph)==3+9*m//2 and len(graph['R',0])==m
        assert all(len(v)>=3 for u,v in graph.items() if u[0] in ('L','A','C'))
        print('labels',m,'vertices',len(graph),'minimum degree',min(map(len,graph.values())),
              'cycle lengths through eight',dict(sorted(counts.items())))
