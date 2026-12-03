"""Screen smaller replacements for T40 against internal cycles and one exterior ear."""
from collections import Counter, deque
from itertools import combinations, permutations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "physical_dichotomy" / "completion_results.json"


def adjacency(edges, vertices):
    graph = {v: set() for v in vertices}
    for a, b in edges:
        if a == b or b in graph[a]:
            return None
        graph[a].add(b)
        graph[b].add(a)
    return graph


def candidates(graph, ports):
    edges = {(a, b) for a in graph for b in graph[a] if a < b}
    for a, b in combinations(graph, 2):
        if a in ports and b in ports:
            continue
        # Identifying two distinct ports would give a zero-length terminal route.
        # Keep the sole labeled terminal, if any, under its original name.
        if b in ports:
            a, b = b, a
        if graph[a] & graph[b]:
            continue  # Every common neighbor loses one of its cubic incidences.
        adjacent = b in graph[a]
        rewritten = [(a if x == b else x, a if y == b else y) for x,y in edges
                     if {x,y} != {a,b}]
        h = adjacency(rewritten, graph.keys() - {b})
        yield ("contract" if adjacent else "identify"), [a,b], h
    for a,b in combinations(sorted(graph.keys()-ports),2):
        left = sorted(graph[a]-{b})
        right = sorted(graph[b]-{a})
        rest = [(x,y) for x,y in edges if a not in (x,y) and b not in (x,y)]
        for targets in permutations(right):
            h = adjacency(rest+list(zip(left, targets)), graph.keys()-{a,b})
            if h is not None:
                yield ("splice_adjacent" if b in graph[a] else "splice_disjoint"), [a,b,list(targets)], h


def shortest(graph, start):
    paths = {start: [start]}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in sorted(graph[u]):
            if v not in paths:
                paths[v] = paths[u] + [v]
                queue.append(v)
    return paths


def dyadic(graph):
    for length in (4,8,16,32):
        for a in sorted(graph):
            def visit(path, used):
                v = path[-1]
                if len(path) == length:
                    return path if a in graph[v] else None
                for w in sorted(graph[v]):
                    if w > a and w not in used:
                        hit = visit(path+[w],used | {w})
                        if hit is not None:
                            return hit
                return None
            hit = visit([a],{a})
            if hit is not None:
                return hit


def main():
    base = json.loads(BASE.read_text())[-1]["result"]
    graph = adjacency(base["T"],range(len(base["color"])))
    ports = {a for a in graph if len(graph[a])==2}
    menus = {tuple(r["ports"]):set(r["lengths"]) for r in
             json.loads((HERE/"single_paths.json").read_text())["spectra"]}
    counts = Counter()
    records = []
    for typ, move, h in candidates(graph,ports):
        assert h is not None and all(len(h[v])>=3-(v in ports) for v in h)
        # A rejected one-ear route can be closed to C128 with a private path.
        # Any original mixed lift then has to be 128 as well, by the order bound.
        witness = None
        for a in sorted(ports):
            paths = shortest(h,a)
            for b in sorted(ports):
                if a<b and b in paths and len(paths[b])-1 not in menus[a,b]:
                    witness = ("ear",paths[b])
                    break
            if witness is not None:
                break
        if witness is None:
            cycle = dyadic(h)
            witness = ("internal",cycle) if cycle is not None else ("survivor",[])
        counts[typ,witness[0]] += 1
        records.append([typ,move,*witness])
    result = {"counts":{f"{t}/{s}":n for (t,s),n in sorted(counts.items())},
              "witnesses":records}
    (HERE/"patch_replacements.json").write_text(json.dumps(result,separators=(",",":"))+"\n")
    print(result["counts"])


if __name__ == "__main__":
    main()
