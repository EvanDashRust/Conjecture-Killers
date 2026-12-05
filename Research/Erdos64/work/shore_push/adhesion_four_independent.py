"""Independent edge-subset and component-count audit of the four-gate grammar."""

from functools import lru_cache
from itertools import combinations, product
from adhesion_four_displays import forests_for, leaf_profile, local_pairings, states, transfer


ANTICHAIN = [[7], [126, 447], [255, 383, 415], [255, 311], [251, 383, 447],
             [95, 447], [255, 383, 446]]


def components(edges, vertices):
    adj = {v: set() for v in vertices}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    result = []
    while adj:
        seed = next(iter(adj))
        todo = [seed]
        reached = set()
        while todo:
            v = todo.pop()
            reached.add(v)
            todo.extend(adj[v] - reached)
        result.append(reached)
        for v in reached:
            del adj[v]
    return result


def shape(edges, tips):
    """A forest as the tip sets of its pieces, each with all edge splits."""
    vertices = {v for e in edges for v in e} | set(tips)
    result = []
    for part in components(edges, vertices):
        labels = tuple(sorted(set(tips) & part))
        if len(labels) < 2:
            continue
        local = [e for e in edges if e[0] in part]
        cuts = set()
        for i in range(len(local)):
            ls = components(local[:i] + local[i+1:], part)
            split = tuple(sorted(tuple(sorted(c & set(labels))) for c in ls))
            if split[0] and split[1]:
                cuts.add(split)
        result.append((labels, tuple(sorted(cuts))))
    return tuple(sorted(result))


@lru_cache(None)
def all_shapes(tips):
    # Generate all binary trees by leaf insertion. Cut arbitrary edges,
    # prune unlabeled twigs by the split encoding, and retain forests
    # in which every tip belongs to a piece with at least two labels.
    trees = [((tips[0], tips[1]),)]
    for i, u in enumerate(tips[2:], 1):
        trees = [t[:j] + t[j+1:] + ((v, -i), (w, -i), (-i, u))
                 for t in trees for j, (v, w) in enumerate(t)]
    found = set()
    for tree in trees:
        for keep in range(1, 1 << len(tree)):
            edges = [e for j, e in enumerate(tree) if keep >> j & 1]
            sh = shape(edges, tips)
            if sum(len(ls) for ls, _ in sh) == len(tips):
                found.add(sh)
    return found


def true_forest(shape_key, tags, layer):
    # Collapse each nonempty complementary component and central tree
    # component separately, keeping one distinct join per real gate.
    edges = []
    for i, (tips, _) in enumerate(shape_key):
        for u in tips:
            side, arm = divmod(u, 2)
            tag = tags[side]
            doubled = tag in (1 + 2*layer, 2 + 2*layer)
            # On the parent side we need the complement of the recorded
            # inside tag. Exactly one side of a 2-edge cut in a tree
            # connects its two gates.
            direction_connected = not doubled or ((tag % 2 == 0) == (side == 0))
            edges.append((("in", i), (side, 0 if direction_connected else arm)))
    verts = {v for e in edges for v in e}
    return len(edges) == len(verts) - 1 and len(components(edges, verts)) == 1


@lru_cache(None)
def true_paths(edges):
    verts = {v for e in edges for v in e}
    all_paths = {}
    for mask in range(1 << len(edges)):
        taken = [e for j, e in enumerate(edges) if mask >> j & 1]
        degree = {v: 0 for v in verts}
        for a, b in taken:
            degree[a] += 1
            degree[b] += 1
        if any((v < 0 and d not in (0, 2)) or (v >= 0 and d > 1) for v, d in degree.items()):
            continue
        ends = [v for v, d in degree.items() if d == 1]
        pairs = [tuple(sorted(part & set(ends))) for part in components(taken, [v for v,d in degree.items() if d])]
        assert all(len(x) == 2 for x in pairs)
        pair_tuple = tuple(sorted(pairs))
        endpoint_mask = sum(1 << v for v in ends)
        assert all_paths.setdefault(endpoint_mask, pair_tuple) == pair_tuple
    assert all_paths == local_pairings(edges)
    return all_paths


def joined(target, left, right, chart):
    # Fix each parent pairing and both child pairings, so all local
    # terminal masks are known before any wiring is searched. Direct
    # component intersections give the induced pairing at the parent.
    by_parent = {s: i for i, s in enumerate(target)}
    out = 0
    for p, index in by_parent.items():
        masks = [0, 0, 0]
        edges = []
        for side, pairs in enumerate((p, left, right)):
            for a, b in pairs:
                x = (a[0], 2*side + a[1])
                y = (b[0], 2*side + b[1])
                for c, tip in (x, y):
                    masks[c] |= 1 << tip
                if side:
                    edges.append((x, y))
        for c, forest in enumerate(chart):
            pair = true_paths(forest).get(masks[c])
            if pair is None:
                break
            edges.extend([((c, a), (c, b)) for a, b in pair])
        else:
            verts = {v for e in edges for v in e}
            per_component = [tuple(sorted(v for v in part if v[1] < 2))
                             for part in components(edges, verts)]
            if tuple(sorted(per_component)) == p:
                out |= 1 << index
    return out


def main():
    charts = joins = induct = 0
    seen = set()
    minimum_closing_choices = 9
    for p in (0, 1, 3, 5):
        assert any(leaf_profile(p) & row == row for row in ANTICHAIN[p])
        singles = sum(1 << j for j, pairing in enumerate(states(p)) if len(pairing) == 1)
        complement = (p + 1) if p else 0
        for row in ANTICHAIN[complement]:
            choices = (row & leaf_profile(p) & singles).bit_count()
            minimum_closing_choices = min(minimum_closing_choices, choices)
            assert choices
    for p, l, r in product(range(7), repeat=3):
        if l > r:
            continue
        tags = (p, l, r)
        pools = []
        for c in range(3):
            pool = forests_for(c, *tags)
            tips = tuple(2*j + arm for j, tag in enumerate(tags)
                         for arm in range(1 + int(tag in (1 + 2*c, 2 + 2*c))))
            key = tuple((tag in (1+2*c, 2+2*c), tag % 2) if tag in (1+2*c, 2+2*c)
                        else (False, 0) for tag in tags)
            if key not in seen:
                seen.add(key)
                want = {s for s in all_shapes(tips) if true_forest(s, tags, c)}
                assert {shape(es, tips) for es in pool} == want
            pools.append(pool)
        for chart in product(*pools):
            expect = {(i, j): m for i, j, m in transfer(tags, chart)}
            actual = {}
            for i, a in enumerate(states(l)):
                for j, b in enumerate(states(r)):
                    outcome = joined(states(p), a, b, chart)
                    assert outcome == expect.get((1<<i, 1<<j), 0)
                    actual[i, j] = outcome
                    joins += 1
            for x, y in product(ANTICHAIN[l], ANTICHAIN[r]):
                result = 0
                for (i, j), out in actual.items():
                    if x >> i & 1 and y >> j & 1:
                        result |= out
                assert any((z & result) == z for z in ANTICHAIN[p])
                induct += 1
            charts += 1
    print(f"one-layer exterior classes={len(seen)}, distinct physical forests checked "
          f"by edge subsets={true_paths.cache_info().currsize}, central charts={charts}, "
          f"ordered child-pairing checks={joins}, certificate induction checks={induct}, "
          f"minimum compatible single-path choices at closing leaf={minimum_closing_choices}")


if __name__ == "__main__":
    main()
