"""Synthesize small comparison graphs on one copy each of two actual shores.

The two marked edges stand for whole simple terminal paths, with no offset
included. The ordinary graph is exhaustively labeled at each fixed size.
"""
from itertools import combinations
import argparse
import json


def offset_sets(graph, marks):
    n = len(graph)
    incident = [[(v, 0) for v in range(n) if graph[u] >> v & 1] for u in range(n)]
    for bit, (u,v) in enumerate(marks):
        incident[u].append((v,1<<bit))
        incident[v].append((u,1<<bit))
    sets = [set() for _ in range(4)]
    def walk(start,u,parent,old_mark,used,active,length):
        for v,mark in incident[u]:
            if v < start or (v==parent and old_mark==mark):
                continue
            hits = active | mark
            cost = length + (mark==0)
            if v==start:
                sets[hits].add(cost)
            elif not used>>v&1:
                walk(start,v,u,mark,used|1<<v,hits,cost)
    for u in range(n):
        walk(u,u,-1,-1,1<<u,0,0)
    return sets


def search(n, permit):
    pairs = tuple(combinations(range(n),2))
    count = checks = 0
    examples = []
    for shared in range(3):
        marks = [(0,1), ((2,3),(0,2),(0,1))[shared]]
        if max(marks[1])>=n:
            continue
        graph = [0]*n
        ports = [sum(v in edge for edge in marks) for v in range(n)]
        need = [max(0,3-2*d) for d in ports]
        def extend(i):
            nonlocal count,checks
            if i == n:
                count += 1
                linked = 1
                while True:
                    reach = linked
                    for v in range(n):
                        if linked>>v&1:
                            reach |= graph[v]
                            for a,b in marks:
                                if v==a or v==b:
                                    reach |= (1<<a)|(1<<b)
                    if reach==linked:
                        break
                    linked = reach
                if linked.bit_count()!=n:
                    return
                checks += 1
                sig = offset_sets(graph,marks)
                if any(x>=4 and x&(x-1)==0 for x in sig[0]):
                    return
                if all(sig[j]<=permit[j] for j in (1,2,3)):
                    if len(examples)<3:
                        examples.append(dict(marks=marks,edges=[(u,v) for u,v in pairs if graph[u]>>v&1],
                                             signature=[sorted(x) for x in sig]))
                return
            free = tuple(range(i+1,n))
            lower = max(0,need[i]-graph[i].bit_count())
            for r in range(lower,len(free)+1):
                for selected in combinations(free,r):
                    # A new ordinary square always disqualifies the graph.
                    if any(graph[x]&graph[y] for x,y in combinations(selected,2)):
                        continue
                    if any(graph[w]&graph[x] for w in range(i) if graph[i]>>w&1 for x in selected):
                        continue
                    for v in selected:
                        graph[i] |= 1<<v
                        graph[v] |= 1<<i
                    extend(i+1)
                    for v in selected:
                        graph[i] ^= 1<<v
                        graph[v] ^= 1<<i
        extend(0)
    return {"order":n, "labeled_completions":count, "connected":checks, "examples":examples}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders",nargs="+",type=int)
    parser.add_argument("--left",nargs="+",type=int,default=[4])
    parser.add_argument("--right",nargs="+",type=int,default=[2,3,4])
    parser.add_argument("--both",nargs="+",type=int,default=[5])
    args=parser.parse_args()
    for n in args.orders:
        print(json.dumps(search(n,[None,set(args.left),set(args.right),set(args.both)])),flush=True)
