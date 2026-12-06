"""Audit the recorded cage paths for a single physical bubble and a pre-existing gate join."""

import gzip
import json
import sys
from collections import Counter

from fixed_companion_gate import host


def bubble(q, z):
    left = 0
    while q[left + 1] == z[left + 1]:
        left += 1
    right = 1
    while q[-right - 1] == z[-right - 1]:
        right += 1
    assert left + right < min(len(q), len(z))
    short_interior = q[left + 1:len(q) - right]
    long_interior = z[left + 1:len(z) - right]
    return set(short_interior).isdisjoint(long_interior)


def main():
    adj = host(sys.argv[1])
    edges = [(u, v) for u, ns in enumerate(adj) for v in ns if u < v]
    with gzip.open(sys.argv[2], "rt", encoding="ascii") as stream:
        witnesses = json.load(stream)
    by_case = Counter()
    for i, j, k, p, q, z in witnesses:
        e, f = edges[i], edges[j]
        gates = ((e, f), ((e[0], f[0]), (e[1], f[1])),
                 ((e[0], f[1]), (e[1], f[0])))[k]
        existing = sum(v in adj[u] and tuple(sorted((u, v))) not in (e, f)
                       for u, v in gates)
        assert existing <= 1
        assert bubble(q, z)
        assert set(p).isdisjoint(q) and set(p).isdisjoint(z)
        by_case[("original" if k == 0 else "transverse", existing, abs(len(q)-len(z)))] += 1
    for case, count in sorted(by_case.items()):
        print(*case, count)
    print("total single-bubble witnesses", sum(by_case.values()))


if __name__ == "__main__":
    main()
