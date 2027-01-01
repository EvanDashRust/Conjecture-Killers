"""Geometry of early parts and annular tests in a receiver.

Requires NetworkX. These controls use arbitrary synthetic graphs. Only
the stated distance, cut, and linear-independence assertions are tested.
"""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
from random import Random
import re
import networkx as nx

C = Counter()
RNG = Random(8161842)
HERE = Path(__file__).resolve().parent


def refs():
    for source in ("radial_uniform_gap_layers.md",):
        for link in re.findall(r"\]\(([^)]+)\)", (HERE/source).read_text(encoding="utf8")):
            if "://" in link:
                continue
            name, _, anchor = link.partition("#")
            path = HERE / name
            assert path.is_file(), link
            if anchor:
                headers = (x.lstrip("# ").lower() for x in path.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                assert anchor in {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}, link
            C["local references"] += 1


def plain_dist(G, source):
    distance = {v: 0 for v in source}
    Q = deque(sorted(source))
    while Q:
        x = Q.popleft()
        for y in G[x]:
            if y not in distance:
                distance[y] = distance[x]+1
                Q.append(y)
    return distance


def shortcut_control():
    U = nx.Graph()
    nx.add_path(U, ["u", "l0", "m", "l1", "v"])
    for i in "01":
        nx.add_path(U, ["l"+i, "e"+i, "h"+i, "d"+i, "w"+i, "z"])
        nx.add_path(U, ["z", "s"+i, "t"+i, "u"+i, "q"+i])
    levels = {v: d+1 for v, d in plain_dist(U, {"u", "v", "z"}).items()}
    assert [levels[x] for x in ("m", "e1", "h1", "d1", "w1")] == [3, 3, 4, 3, 2]
    source = nx.node_connected_component(U.subgraph(x for x in U if levels[x]<=3), "u")
    target = {x for x in U if levels[x] == 5}
    def cut(S):
        V = nx.restricted_view(U, S, [])
        return not any(nx.has_path(V, a, b) for a in source-S for b in target-S)
    assert cut({"z"})
    assert not any(cut({x}) for x in U if levels[x] >= 3)
    assert cut(target) and len(target) == 2
    C["strict earlier-level bottleneck failures"] += 1


def dim(rows):
    bits = {}
    for x in rows:
        while x:
            p = x.bit_length()
            if p not in bits:
                bits[p] = x
                break
            x ^= bits[p]
    return len(bits)


def one_trial():
    n, H = RNG.randint(6, 15), RNG.randint(2, 6)
    # One path-like seed at each old contact. Distinct seeds may have
    # the same contact. New links are physical paths of nonuniform length.
    labels = [-RNG.randint(1, n//2+1) for _ in range(n)]
    U = nx.Graph()
    ends, feet = [], {}
    for label in labels:
        first = len(U)
        nx.add_path(U, list(range(first, first+2*H-1)))
        feet[first+H-1] = label
        ends.append((first, first+2*H-2))
    lengths = [2]+[RNG.randint(3, 11) for _ in range(1, n-1)]
    for i, length in enumerate(lengths):
        j = len(U)
        nx.add_path(U, [ends[i][1]]+list(range(j,j+length-1))+[ends[i+1][0]])
    for _ in range(RNG.randrange(5)):
        a,b = RNG.sample(ends,2)
        j = len(U)
        nx.add_path(U,[a[0]]+list(range(j,j+RNG.randint(3,10)))+[b[1]])
    depth = {v:d+1 for v,d in plain_dist(U, set(feet)).items()}
    seeds = list(nx.connected_components(U.subgraph(v for v in U if depth[v] <= H)))
    assert len(seeds) == n and all(len(D & set(feet)) == 1 for D in seeds)
    num = {v:i for i,D in enumerate(seeds) for v in D}
    T = H+1
    active = set()
    for Q in nx.connected_components(U.subgraph(v for v in U if depth[v] <= T)):
        if sum(bool(Q & D) for D in seeds) >= 2:
            active.update(Q)
    assert active
    def cost(x, y, attr):
        return int(x not in num or y not in num or num[x] != num[y])
    f = nx.multi_source_dijkstra_path_length(U, active, weight=cost)
    assert all(len({f[x] for x in D}) == 1 for D in seeds)
    assert all(depth[x] <= T+f[x] for x in U)
    C["flat early components"] += n
    if max(f.values()) < 2:
        return
    for trial in range(5):
        s = RNG.randint(2, max(f.values()))
        r = RNG.randrange(s)
        outer = {v for v in U if f[v] == s}
        inner = {v for v in U if f[v] <= r}
        Z = set(outer)
        candidates = [v for v in sorted(num) if r <= f[v] < s]
        if candidates:
            Z.update(RNG.sample(candidates, min(len(candidates), RNG.randint(2, 7))))
        kept = set(Z)
        A = {v for v in U if f[v] <= s}
        for Q in nx.connected_components(U.subgraph(A-Z)):
            if Q & inner:
                assert not (Q & outer)
                kept |= Q
        pieces = [Q for Q in nx.connected_components(U.subgraph(kept)) if Q & active]
        R = set.union(*pieces)
        assert inner <= R
        assert all(set(U[x]) <= R for x in R-Z)
        whole = [D for D in seeds if D <= R]
        partial = [D for D in seeds if D & R and not D <= R]
        assert all(D & Z for D in partial)
        assert len(partial) <= len(Z)
        assert all(sum(D <= Q for D in whole) >= 2 for Q in pieces)
        assert all(D <= R for D in seeds if any(f[v] < r for v in D & R))
        C["restored two-distance cuts"] += 1
        C["split initial parts"] += len(partial)
        H0 = U.subgraph(R).copy()
        for v,y in feet.items():
            if v in R:
                H0.add_edge(v,y)
        used = {feet[v] for D in whole for v in D if v in feet}
        if len(used) >= 2:
            nx.add_path(H0, sorted(used))
        basis = nx.cycle_basis(H0)
        coeff = {}
        for i, cycle in enumerate(basis):
            for v,y in zip(cycle, cycle[1:]+cycle[:1]):
                key = tuple(sorted((v,y)))
                coeff[key] = coeff.get(key, 0) ^ (1 << i)
        rows = [coeff.get((feet[v],v),0) for D in whole for v in D if v in feet]
        assert dim(rows) >= len(whole)-len(pieces)
        C["independent projected demands"] += len(whole)-len(pieces)
        C["labels with no added connector"] += len(set(H0)-R-used)


if __name__ == "__main__":
    refs()
    shortcut_control()
    for _ in range(160):
        one_trial()
    for key, n in sorted(C.items()):
        print(key, "=", n)
    print("PASS literal two-distance geometry only. No order-comparison verification.")
