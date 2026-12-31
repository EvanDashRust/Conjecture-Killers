"""Independent integer-only replay of the abelian circuit certificates."""

import json
from collections import Counter
from itertools import combinations, pairwise
from pathlib import Path


def expected():
    # Construct the undirected frames independently of the edge enumeration.
    def rails(n, twisted=False, open_ends=False):
        e = [(j, n + j) for j in range(n)]
        for i in range(2):
            side = list(range(i * n, (i + 1) * n))
            e.extend(pairwise(side))
            if not open_ends:
                e.append((side[-1], (1 - i) * n if twisted else side[0]))
        return e

    frames = {
        "K4": list(combinations(range(4), 2)),
        "theta": [(0, 1)] * 3,
        "double_pair": [(0, 1), (1, 2)] * 2,
        "parallel": rails(2),
        "prism3": rails(3),
        "mob3": rails(3, True),
        "cube": rails(4),
        "mob4": rails(4, True),
        "ladder5": rails(5, open_ends=True),
    }
    for d, n in ((2, 7), (4, 8)):
        frames[f"line{d}"] = [
            (u, v) for u, v in combinations(range(n), 2) if v - u in (1, d)
        ]
    return frames


def graph(edges):
    return Counter(tuple(sorted(e)) for e in edges)


def verify(edges, root):
    n = len(edges)
    d = {s * i: e[::s] for i, e in enumerate(edges, 1) for s in (-1, 1)}
    counts = Counter()

    def voltage(word):
        steps = Counter(word)
        return tuple(steps[a] - steps[-a] for a in range(1, n + 1))

    def walk(cert, relations):
        word, coefs, child = cert
        k = len(word)
        assert k in {2, 4, 8, 16, 32}
        counts[k] += 1
        assert all(type(e) == int and e in d for e in word)
        assert all(
            d[e][0] == d[word[i - 1]][1] and e != -word[i - 1]
            for i, e in enumerate(word)
        )
        assert len(coefs) == len(relations) and all(type(q) == int for q in coefs)
        predicted = tuple(
            sum(q * R[i] for q, R in zip(coefs, relations)) for i in range(n)
        )
        assert predicted == voltage(word)
        splits = set()
        for i, j in combinations(range(k), 2):
            if d[word[i]][0] == d[word[j]][0]:
                V = voltage(word[i:j])
                assert any(V)
                if next(x for x in V if x) < 0:
                    V = tuple(-x for x in V)
                splits.add(V)
        assert len(child) == len(splits)
        for C, V in zip(child, sorted(splits)):
            walk(C, relations + [V])

    walk(root, [])
    return [counts[k] for k in (2, 4, 8, 16, 32)]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    bank = json.loads(
        Path(__file__)
        .with_name("abelian_circuit_witnesses.json")
        .read_text(encoding="ascii")
    )
    assert set(bank) == set(expected())
    total = 0
    print("Frame | nodes by walk length 2, 4, 8, 16, 32")
    for name, E in expected().items():
        edges, root = bank[name]
        assert graph(edges) == graph(E)
        chk = verify(edges, root)
        if name == "theta":
            assert chk[-1] == 0  # This frame is also used after subdivision once.
        print(name, *chk)
        total += sum(chk)
    print("Total checked nodes", total)
