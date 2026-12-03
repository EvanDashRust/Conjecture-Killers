"""Single-anchor capacity on the fixed 40-site substrate, without completing it.

For every possible triangle-free same-color anchor, build the graph of other
mates which do not close a target simple circuit with it. Determine whether
this graph has enough internal pairs for each literal maximum-cut inequality.
"""
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    data = json.loads((HERE / "completion_results.json").read_text())[-1]["result"]
    band_data = json.loads((HERE / "review/adversary_verification.json").read_text())
    colors = data["color"]
    edges = [tuple(edge) for edge in data["T"]]
    neighbors = [set() for _ in colors]
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    marks = tuple(v for v, row in enumerate(neighbors) if len(row) == 2)
    hosts = [(a, b) for a, b in combinations(marks, 2)
             if colors[a] == colors[b] and neighbors[a].isdisjoint(neighbors[b])]
    subsets = [("whole", set(range(len(colors))))]
    for offset in (0, 5):
        # The shift by five columns is a color-interchanging automorphism.
        # Obtain it by moving both ends of each corridor and following its sites.
        shift = {v: (v // 10)*10 + (v % 10 + offset) % 10 for v in range(20)}
        for a in range(20):
            for first in neighbors[a]:
                old, cur, path = a, first, []
                while cur in marks:
                    path.append(cur)
                    old, cur = cur, next(x for x in neighbors[cur] if x != old)
                if a >= cur or not path:
                    continue
                for step in neighbors[shift[a]]:
                    prev, tip, image = shift[a], step, []
                    while tip in marks:
                        image.append(tip)
                        prev, tip = tip, next(x for x in neighbors[tip] if x != prev)
                    if tip == shift[cur]:
                        assert len(image) == len(path)
                        shift.update(zip(path, image))
                        break
        assert len(set(shift.values())) == len(colors)
        assert {tuple(sorted((shift[a], shift[b]))) for a, b in edges} == {
            tuple(sorted(edge)) for edge in edges}
        subsets.append((f"band+{offset}", {shift[v] for v in band_data["improving_bands"][0]}))

    # For each anchor, a single depth-first traversal with the anchor inserted
    # generates the paths between each pair of potential second-mate endpoints.
    # The two endpoint orders give the same cycle; store only the lesser root.
    output = {}
    for limit in (8, 16, 32):
        rows = []
        for anchor in hosts:
            candidates = {g for g in hosts if set(g).isdisjoint(anchor)}
            bad = set()
            tree = [set(row) for row in neighbors]
            a,b = anchor
            tree[a].add(b)
            tree[b].add(a)
            # Mark a prospective mate as soon as one cycle of a target length
            # has been found. No witness is inferred from a returning walk.
            for start in marks:
                goals = {u for s, u in candidates if s == start}
                if not goals:
                    continue
                def visit(v, visited, count, used):
                    if used and count >= 4 and count & (count-1) == 0 and v in goals:
                        bad.add((start,v))
                        goals.remove(v)
                    if count == limit or not goals:
                        return
                    for w in tree[v]:
                        if not (visited >> w) & 1:
                            is_anchor = (v == a and w == b) or (v == b and w == a)
                            visit(w, visited | (1 << w), count + 1, used or is_anchor)
                visit(start, 1 << start, 1, False)
            neutral = candidates - bad
            neutral_inc = {v: set() for v in marks}
            for i,j in neutral:
                neutral_inc[i].add(j)
                neutral_inc[j].add(i)
            @lru_cache(None)
            def capacity(sites):
                if len(sites) < 2:
                    return 0
                v = min(sites, key=lambda i: len(neutral_inc[i] & sites))
                other = sites - {v}
                return max([capacity(other)] + [
                    1 + capacity(other - {j}) for j in neutral_inc[v] & other])
            fails = {}
            for name, B in subsets:
                internal = frozenset(set(marks) & B)
                bcut = sum((i in B) != (j in B) for i,j in edges)
                avail = capacity(internal - set(anchor)) + int(set(anchor) <= B)
                deficit = len(internal) - 2*avail - bcut
                if deficit > 0:
                    fails[name] = deficit
            rows.append(dict(anchor=anchor, neutral=len(neutral), certificates=fails))
        output[str(limit)] = rows
        print(f"Up to {limit}: {len(rows)} candidate anchors, "
              f"{sum(bool(r['certificates']) for r in rows)} obstructed; "
              f"whole substrate {sum('whole' in r['certificates'] for r in rows)}; "
              f"remaining neutral degrees {dict(Counter(r['neutral'] for r in rows))}",
              flush=True)
    (HERE / "anchor_capacity.json").write_text(json.dumps(output, separators=(",",":"))+"\n")


if __name__ == "__main__":
    main()
