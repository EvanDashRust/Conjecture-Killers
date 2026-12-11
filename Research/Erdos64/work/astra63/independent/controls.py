"""Compare the optimizer to exhaustive labeled graphs on small inputs."""

from itertools import combinations
from pathlib import Path
import subprocess
import sys


def forbidden(graph, through=None):
    # Enumerate simple cycles from a specified vertex or from their least vertex.
    def visit(path):
        a, b = path[0], path[-1]
        if len(path) in (3, 4, 8) and a in graph[b]:
            return True
        if len(path) < 8:
            for c in graph[b]:
                if (through is not None or c > a) and c not in path and visit(path + (c,)):
                    return True
        return False

    if through is not None:
        # The previous graph was valid. New cycles must visit this endpoint.
        for a, b in combinations(graph[through], 2):
            if a in graph[b] or len(graph[a] & graph[b]) > 1:
                return True
        return visit((through,))
    return any(visit((i,)) for i in range(len(graph)))


def reference(sizes, b):
    m = len(sizes)
    begin = m + 1
    stop = begin + sum(sizes)
    n = stop + b
    graph = [set() for _ in range(n)]

    def add(i, j):
        graph[i].add(j)
        graph[j].add(i)

    v = begin
    for label, size in enumerate(sizes, 1):
        add(0, label)
        for _ in range(size):
            add(label, v)
            v += 1

    counts = [0, 0, 0, 0]

    # Assign every possible edge inside A union B by its lower endpoint.
    # No use of the active-label decomposition or anonymous fresh vertices.
    def assign(i):
        if i == n:
            deg = sorted(len(row) for row in graph[stop:])
            for req in (1, 2, 3):
                if deg[0] >= req - 1 and (b == 1 or deg[1] >= req):
                    counts[req] += 1
            return
        minimum = max(0, 3 - len(graph[i])) if i < stop else 0
        for k in range(minimum, n - i):
            for subset in combinations(range(i + 1, n), k):
                for j in subset:
                    add(i, j)
                if not subset or not forbidden(graph, i):
                    assign(i + 1)
                for j in subset:
                    graph[i].remove(j)
                    graph[j].remove(i)
    assign(begin)
    return counts


def check_witness(output, sizes, limit, req):
    lines = output.splitlines()
    fields = dict(s.split("=") for s in lines[0].split()[1:])
    n, b, w = (int(fields[x]) for x in ("n", "B", "w"))
    graph = []
    for i in range(n):
        label, rest = lines[i + 1].split(":")
        assert int(label) == i
        neighbors = list(map(int, rest.split()))
        assert len(neighbors) == len(set(neighbors))
        graph.append(set(neighbors))
    for i in range(n):
        assert i not in graph[i]
        assert all(0 <= j < n and i in graph[j] for j in graph[i])
    m = len(sizes)
    assert b == 1 + m + sum(sizes) and 1 <= n-b <= limit and b <= w < n
    assert graph[0] == set(range(1, m + 1))
    assert sorted(len(graph[i]) - 1 for i in graph[0]) == sorted(sizes)
    for i in range(m + 1, b):
        assert len(graph[i] & graph[0]) == 1 and len(graph[i]) >= 3
    for i in range(b, n):
        assert not graph[i] & graph[0] and len(graph[i]) >= req - (i == w)
    assert not forbidden(graph)


def main(executable):
    if not __debug__:
        raise RuntimeError("run Python with assertions enabled")
    for sizes in [(2, 2), (2, 3)]:
        m, e = len(sizes), sum(sizes) - 2 * len(sizes)
        seen = [False] * 4
        for b in range(1, 6):
            counts = reference(sizes, b)
            for req in (1, 2, 3):
                seen[req] |= bool(counts[req])
                result = subprocess.run([executable, str(m), str(e), str(b), str(req)],
                                        capture_output=True, text=True)
                assert result.returncode == int(seen[req]), (sizes, b, req, result)
                if seen[req]:
                    check_witness(result.stdout, sizes, b, req)
                else:
                    assert result.stdout.endswith("result=EXCLUDED\n")
            print(f"sizes={sizes} exact B={b} labeled counts={counts[1:]} OK",
                  flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
