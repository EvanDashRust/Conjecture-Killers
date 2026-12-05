"""Build and replay a Hamiltonian control for private length-two comparisons."""

import argparse
import itertools
import json
import random
from pathlib import Path


def neighborhoods(partner):
    n = len(partner)
    return [[(v-1) % n, (v+1) % n, partner[v]] for v in range(n)]


def limited_ball(start, adjacency, radius):
    seen = {start}
    frontier = {start}
    for _ in range(radius):
        frontier = {v for u in frontier for v in adjacency[u]} - seen
        seen.update(frontier)
    return seen


def make_matching(n, seed):
    rng = random.Random(seed)
    adjacent = [[(i-1) % n, (i+1) % n] for i in range(n)]
    unused = list(range(n))
    rng.shuffle(unused)
    mates = [-1] * n
    while unused:
        first = unused.pop()
        near = limited_ball(first, adjacent, 7)
        valid = [i for i in unused if i not in near]
        if not valid:
            return None
        second = rng.choice(valid)
        unused.remove(second)
        adjacent[first].append(second)
        adjacent[second].append(first)
        mates[first] = second
        mates[second] = first
    return mates


def inverse_columns(neighbors):
    n = len(neighbors)
    whole = (1 << n) - 1
    rows = [sum(1 << w for w in ns) | 1 << (n+i)
            for i, ns in enumerate(neighbors)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if rows[j] >> i & 1), None)
        if pivot is None:
            return None
        rows[i], rows[pivot] = rows[pivot], rows[i]
        for j in range(n):
            if j != i and rows[j] >> i & 1:
                rows[j] ^= rows[i]
    assert all((v & whole) == 1 << i for i, v in enumerate(rows))
    # The inverse of the symmetric adjacency is symmetric.
    columns = [v >> n for v in rows]
    for i, col in enumerate(columns):
        image = 0
        for j, adj in enumerate(neighbors):
            image |= (sum(col >> u & 1 for u in adj) & 1) << j
        assert image == 1 << i
    return columns


def check(partner):
    n = len(partner)
    ns = neighborhoods(partner)
    assert all(0 <= j < n and j != i and partner[j] == i
               and len(set(ns[i])) == 3 for i, j in enumerate(partner))
    # Check girth at least nine via paths in the edge-deleted graph.
    for i in range(n):
        for j in list(ns[i]):
            if i >= j:
                continue
            ns[i].remove(j)
            ns[j].remove(i)
            assert j not in limited_ball(i, ns, 7)
            ns[i].append(j)
            ns[j].append(i)
    # Any cut of size <=3 is an interval on the spanning cycle. The
    # complement of a singleton is omitted by checking only the smaller side.
    min_boundary = n
    for i in range(n):
        inside = set()
        crossing = 0
        for step in range(n // 2):
            v = (i+step) % n
            crossing += -1 if partner[v] in inside else 1
            inside.add(v)
            if step >= 1:
                min_boundary = min(min_boundary, 2 + crossing)
    assert min_boundary >= 4
    cols = inverse_columns(ns)
    if cols is None:
        return None
    mask = (1 << n)-1
    checked = {}
    excluded_small = {}
    for size in (1, 2, 3):
        # Two or more branch--branch rail edges force >=4 omitted incidences.
        # Every rail-aligned edge is unique in the bit count below.
        least_internal = n
        small = 0
        for syndrome in itertools.combinations(range(n), size):
            x = 0
            for a in syndrome:
                x ^= cols[a]
            # A simple comparison of minimum degree two has at least 3 sites.
            if x.bit_count() < 3:
                small += 1
                continue
            rail_edges = (x & (((x << 1) & mask) | (x >> (n-1)))).bit_count()
            least_internal = min(least_internal, rail_edges)
        if 2*least_internal <= 3:
            return None
        checked[size] = least_internal
        excluded_small[size] = small
    return dict(order=n, minimum_proper_interval_boundary=min_boundary,
                rank_GF2=n, minimum_internal_rail_edges_by_syndrome=checked,
                too_small_for_simple_comparison=excluded_small,
                verified_girth_lower_bound=9, spanning_cycle=list(range(n)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--size", type=int, default=256)
    args = parser.parse_args()
    target = Path(__file__).with_suffix(".json")
    if args.generate:
        for seed in range(100):
            partner = make_matching(args.size, seed)
            if partner is None:
                continue
            result = check(partner)
            if result:
                target.write_text(json.dumps(dict(seed=seed, partner=partner,
                                                  verified=result)) + "\n")
                break
        else:
            raise SystemExit("No witness within fixed generation budget")
    saved = json.loads(target.read_text())
    result = check(saved["partner"])
    assert result
    assert json.dumps(result, sort_keys=True) == json.dumps(saved["verified"], sort_keys=True)
    print("seed", saved["seed"])
    print({k: v for k, v in result.items() if k != "spanning_cycle"})


if __name__ == "__main__":
    main()
