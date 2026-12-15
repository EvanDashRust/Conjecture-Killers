"""Small physical test for cyclically five-edge-connected cubic partial 4-trees."""
from itertools import combinations


def test(n):
    graph = [set() for _ in range(n)]
    base = [(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9)]
    for u, v in base:
        graph[u].add(v)
        graph[v].add(u)
    count = 0
    minimum = None
    def allowed(a,b):
        if a==b or b in graph[a] or graph[a]&graph[b]:
            return False
        return not any(graph[v]&graph[b] for v in graph[a])
    def finish():
        nonlocal count, minimum
        need = next((i for i in range(4,n) if len(graph[i])<3), None)
        if need is None:
            count += 1
            tours = []
            def walk(start, path):
                if len(path) == 8:
                    if start in graph[path[-1]] and path[1]<path[-1]:
                        tours.append({tuple(sorted((v,path[i-1]))) for i,v in enumerate(path)})
                    return
                for w in graph[path[-1]]:
                    if w>start and w not in path:
                        walk(start,path+[w])
            for start in range(n):
                walk(start,[start])
            all_edges = [(i,j) for i in range(n) for j in graph[i] if i<j]
            m = min(sum(e not in tour for tour in tours) for e in all_edges)
            assert m>0, (graph, all_edges, tours)
            minimum = m if minimum is None else min(minimum,m)
            return
        available = [j for j in range(need+1,n) if len(graph[j])<3 and allowed(need,j)]
        for selected in combinations(available,3-len(graph[need])):
            inserted = []
            for v in selected:
                if not allowed(need,v):
                    break
                graph[need].add(v)
                graph[v].add(need)
                inserted.append(v)
            else:
                finish()
            for v in inserted:
                graph[need].remove(v)
                graph[v].remove(need)
    finish()
    print("order", n, "completions of the fixed breadth-two tree", count,
          "minimum eight-cycles avoiding any specified physical edge", minimum)
    assert count>0


if __name__=="__main__":
    test(10)
    test(12)
