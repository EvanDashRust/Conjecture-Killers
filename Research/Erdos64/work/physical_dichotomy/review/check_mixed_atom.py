"""Independent finite check of the mixed-weight atom matching instances."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from pathlib import Path
import json


def physical(record):
    n = record["n"]
    adj = [set() for _ in range(n)]
    for index, (left, right) in enumerate(record["edges"]):
        previous = left
        for _ in range(1 + (record["odd"] >> index & 1)):
            site = len(adj)
            adj.append({previous})
            adj[previous].add(site)
            previous = site
        adj[previous].add(right)
        adj[right].add(previous)
    marks = range(n, len(adj))
    assert all(len(adj[v]) == 2 for v in marks)
    assert {v for v in range(n) if len(adj[v]) == 2} == set(record["ports"])
    assert sorted(len(adj[v]) for v in range(n)) == [2, 2] + [3] * (n - 2)
    color = {0: 0}
    queue = [0]
    for v in queue:
        for w in adj[v]:
            if w not in color:
                color[w] = 1 - color[v]
                queue.append(w)
            assert color[v] != color[w]
    assert len(color) == len(adj)
    return adj, marks, color


def maximum_mates(record):
    adj, marks, color = physical(record)
    lengths = (4, 8, 16, 32)
    assert len(adj) < 64
    for root in range(len(adj)):
        def crossing_cycle(v, used, depth):
            if depth in lengths and root in adj[v]:
                return True
            return any(crossing_cycle(w, used | 1 << w, depth + 1) for w in adj[v]
                       if w > root and not used >> w & 1)

        assert not crossing_cycle(root, 1 << root, 1)
    paths = defaultdict(lambda: defaultdict(list))
    # Two chords in a simple circle leave two vertex-disjoint ordinary paths.
    # Store every simple crossing path between marked endpoints, by its length.
    for start in marks:
        def extend(v, used, depth):
            if v > start:
                paths[start, v][depth].append(used)
            if depth == max(lengths) - 3:
                return
            for w in adj[v]:
                if not used >> w & 1:
                    extend(w, used | 1 << w, depth + 1)

        extend(start, 1 << start, 0)

    def bad_pair(e, f):
        a, b = e
        for c, d in (f, f[::-1]):
            ps = paths[tuple(sorted((a, c)))]
            qs = paths[tuple(sorted((b, d)))]
            for length, first in ps.items():
                for order in lengths:
                    second = qs.get(order - 2 - length, ())
                    if any(not x & y for x in first for y in second):
                        return True
        return False

    pairs = [(a, b) for a, b in combinations(marks, 2)
             if color[a] == color[b] and adj[a].isdisjoint(adj[b])]
    available_at = {v: 0 for v in marks}
    for i, (a, b) in enumerate(pairs):
        available_at[a] |= 1 << i
        available_at[b] |= 1 << i
    conflict = [available_at[a] | available_at[b] for a, b in pairs]
    for i, j in combinations(range(len(pairs)), 2):
        if not (conflict[i] >> j & 1) and bad_pair(pairs[i], pairs[j]):
            conflict[i] |= 1 << j
            conflict[j] |= 1 << i

    @cache
    def match(free):
        if not free:
            return 0
        # All matchings either leave v free or use one of its surviving pairs.
        options = min((p for edges in available_at.values() if (p := edges & free)),
                      key=int.bit_count)
        best = match(free & ~options)
        while options:
            pick = options & -options
            index = pick.bit_length() - 1
            best = max(best, 1 + match(free & ~conflict[index]))
            options ^= pick
        return best

    maximum = match((1 << len(pairs)) - 1)
    return len(marks), len(pairs), maximum, match.cache_info().currsize


def main():
    here = Path(__file__).resolve().parent
    records = json.loads((here.parent / "atom_cases.json").read_text())["residual"]
    assert len(records) == 81
    results = []
    counts = Counter()
    for index, record in enumerate(records):
        marks, pairs, maximum, states = maximum_mates(record)
        unmatched = marks - 2 * maximum
        counts[record["n"], record["odd"].bit_count(), marks, maximum, unmatched] += 1
        results.append(dict(index=index, marks=marks, pairs=pairs,
                            max_mates=maximum, min_unmatched=unmatched, states=states))
    for (n, a, d, maximum, unmatched), count in sorted(counts.items()):
        print(f"n={n} odd={a} marks={d} max_mates={maximum} "
              f"min_unmatched={unmatched} cases={count}")
    print("Cases with at most two unmatched sites:",
          sum(r["min_unmatched"] <= 2 for r in results))
    (here / "check_mixed_atom.json").write_text(json.dumps(results, indent=1) + "\n")
    assert all(r["min_unmatched"] > 2 for r in results)


if __name__ == "__main__":
    main()
