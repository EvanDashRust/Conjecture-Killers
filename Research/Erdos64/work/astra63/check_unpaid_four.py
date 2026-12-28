"""Literal controls for the sink at modulus 4. Python 3, no dependencies."""
from collections import Counter
from itertools import product

from check_live_cap import adjacencies, edges, norm, paths, path_edges, sites, three_connected


def sink_check(a, counts):
    n = len(a)
    if min(mask.bit_count() for mask in a[2:]) < 2:
        return
    V = (1 << n) - 1
    P = list(paths(a, 0, 1, V))
    if not P or set().union(*(path_edges(p) for p in P)) != set(edges(a, V)):
        return
    counts["terminal_cores"] += 1
    if len({len(p) % 4 for p in P}) > 1:
        return
    counts["congruent"] += 1
    if any((a[i] & a[j]).bit_count() >= 2 for i in range(n) for j in range(i)):
        return
    counts["square_free"] += 1
    bivalent = sum(1 << i for i in range(2, n) if a[i].bit_count() == 2)
    if any(a[i] & bivalent for i in sites(bivalent)):
        return
    if any((a[i] & bivalent).bit_count() > 2 for i in range(2, n)):
        return
    assert len(P) == 1 and len(P[0]) <= 3
    counts["admissible"] += 1


def rigid_check(a, counts, examples):
    """All labelled capped rigid openings at 0,1 with short pure links."""
    if not a[0] & 2 or not three_connected(a):
        return
    n = len(a)
    V = (1 << n) - 1
    G = a.copy()
    G[0] ^= 2
    G[1] ^= 1
    E = list(edges(G, V))
    F = {e: 1 << i for i, e in enumerate(E)}
    P = [sum(F[e] for e in path_edges(p)) for p in paths(G, 0, 1, V)]
    P.sort(key=lambda p: (p.bit_count(), p))
    lengths = [p.bit_count() for p in P]
    counts["rigid_caps"] += 1
    counts["weight_words"] += 1 << len(E)
    hits = []
    for b in range(1 << len(E)):
        reference = (lengths[0] + (P[0] & b).bit_count()) % 4
        for i in range(1, len(P)):
            if (lengths[i] + (P[i] & b).bit_count()) % 4 != reference:
                break
        else:
            hits.append(b)
    if not hits:
        return
    counts["congruent"] += len(hits)
    for b in hits:
        weights = {e: 1 + int(bool(F[e] & b)) for e in E}
        # Test neighbor limits at the internal sites only.
        overloaded = any(sum(weights[norm(i, j)] == 2 for j in sites(G[i])) >= 3 for i in range(2, n))
        cycle_lengths = set()
        for x, y in E:
            for p in paths(G, x, y, V):
                if len(p) > 2:
                    cycle_lengths.add(weights[x, y] + sum(weights[e] for e in path_edges(p)))
        bad = tuple(sorted(cycle_lengths & {4, 8}))
        counts["overload_%s_forbidden_%s" % (int(overloaded), bad)] += 1
        assert overloaded or bad
        examples.setdefault((overloaded, bad), (n, tuple((x, y, w) for (x, y), w in weights.items())))


def four_chain_check():
    # a is an actual D position. b has no D and must supply a paid old W.
    # At either end an odd-distance a would give an even off-turn price.
    for length in range(1, 14):
        survivors = []
        for word in product("ab", repeat=length - 1):
            letters = "".join(word)
            if "bb" in letters or "bab" in letters:
                continue
            if any(w == "a" and (i % 2 or (length - i) % 2) for i, w in enumerate(word, 1)):
                continue
            survivors.append(letters)
        assert survivors == {1: [""], 2: ["b"]}.get(length, [])
    print("Avoidable strands through length 13: edge or W midpoint")


def main():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    sink, rigid, examples = Counter(), Counter(), {}
    for n in range(3, 7):
        for a in adjacencies(n):
            sink_check(a, sink)
            rigid_check(a, rigid, examples)
    print("sink", dict(sorted(sink.items())))
    print("rigid", dict(sorted(rigid.items())))
    for k, v in sorted(examples.items()):
        print("overloaded, forbidden cycle lengths", k, "example", v)
    four_chain_check()


if __name__ == "__main__":
    main()
