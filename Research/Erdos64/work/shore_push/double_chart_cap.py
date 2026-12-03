"""Glue the two signed caps and check physical paths and all cut demands."""
from collections import deque
from itertools import permutations, product
import json
from chart_cap_vertices import cap_colorings, signatures, sites, unpack
from second_mate_color import circuit, suppressed


def bipartition(graph):
    c = {0: 0}
    todo = [0]
    for u in todo:
        for v in graph[u]:
            if v not in c:
                c[v] = 1 - c[u]
                todo.append(v)
            elif c[v] == c[u]:
                return None
    assert len(c) == len(graph)
    return c


def certify_demands(graph, pairs):
    n = len(graph)
    results = []
    for signs in product((1, -1), repeat=len(pairs)):
        cap = [dict.fromkeys(row, 1) for row in graph] + [{}, {}]
        for (u, v, k), sign in zip(pairs, signs):
            if sign < 0:
                u, v = v, u
            cap[n][u] = k
            cap[v][n+1] = k
        flow = 0
        while True:
            parent = {n: n}
            todo = deque([n])
            while todo and n+1 not in parent:
                u = todo.popleft()
                for v, value in cap[u].items():
                    if value > 0 and v not in parent:
                        parent[v] = u
                        todo.append(v)
            if n+1 not in parent:
                break
            v = n+1
            while v != n:
                u = parent[v]
                cap[u][v] -= 1
                cap[v][u] = cap[v].get(u, 0) + 1
                v = u
            flow += 1
        results.append(flow)
    return results


def alternating_paths(graph, e, f):
    s, t = e
    left = graph[s] - {t}
    right = graph[t] - {s}
    assert len(left) == len(right) == 2 and not left & right
    stack = [(s, {s}, [], False)]
    count = 0
    while stack:
        u, seen, seq, marked = stack.pop()
        for v in graph[u] - seen:
            if v == t:
                count += marked and seq == [0, 1, 0, 1]
                continue
            newseq = seq + ([0] if v in left else [1] if v in right else [])
            if newseq != [0, 1, 0, 1][:len(newseq)]:
                continue
            stack.append((v, seen | {v}, newseq, marked or {u, v} == set(f)))
    return count


def main():
    token = b'M{O___IAOK?g?I?D_'
    g = unpack(token)
    n, hub, root = len(g), 0, (12, 13)
    edges = signatures(g)[0]
    rim = tuple(sites(g[hub]))
    for marker, _, cap in cap_colorings(g, edges, root, hub):
        for perm in permutations(rim):
            graph = [set(row) for row in cap] + [{v+n for v in row} for row in cap]
            for u, v in zip(rim, perm):
                graph[u].add(n+v)
                graph[n+v].add(u)
            other = (root[0]+n, root[1]+n)
            c = bipartition(graph)
            if c is None or c[root[0]] == c[other[0]] or not suppressed(graph):
                continue
            assert c[hub] != c[hub+n]
            flows = certify_demands(graph, [(*root, 1), (*other, 1), (hub, hub+n, 2)])
            if min(flows) != 4:
                continue
            torso = [set(row) for row in graph]
            for z in (hub, hub+n):
                u, v = torso[z]
                torso[u].remove(z)
                torso[v].remove(z)
                torso[u].add(v)
                torso[v].add(u)
                torso[z].clear()
            for a, b in (root, other):
                torso[a].add(b)
                torso[b].add(a)
            counts = [alternating_paths(torso, e, f) for e,f in ((root,other),(other,root))]
            assert counts == [0,0]
            print(json.dumps(dict(cap=token.decode(), removed_hub=hub, marker=marker, gluing=perm,
                                  mates=[root,other], flows=flows, charts=counts,
                                  square=circuit(graph,4))))
            return
    print("no gluing passed the demanded tests")


if __name__ == "__main__":
    main()
