"""Check the actual isomorphism of every raw six-socket survivor to a fixed model.

Use the graph rows written by SixPortCliqueAudit.cs. No external graph package.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path


class Part:
    def __init__(self, row):
        d, n, m, *after = map(int, row.split())
        self.d, self.n = d, n
        assert len(after) == d + 2 * m
        tips = after[:d]
        self.cap = tuple(tips.count(i) for i in range(n))
        assert sum(self.cap) == d
        self.adj = [set() for _ in range(n)]
        for u, v in zip(after[d::2], after[d+1::2]):
            assert 0 <= u < n and 0 <= v < n and u != v and v not in self.adj[u]
            self.adj[u].add(v)
            self.adj[v].add(u)
        self.labels = tuple((k, len(t)) for k, t in zip(self.cap, self.adj))
        assert all(3 <= k + degree <= 6 for k, degree in self.labels)
        self.key = (n, d, tuple(sorted(self.labels)))


def bijection(a, b):
    if a.key != b.key:
        return None
    colors = [a.labels, b.labels]
    while True:
        keys = [[(c[u], tuple(sorted(c[v] for v in part.adj[u])))
                 for u in range(a.n)] for c, part in zip(colors, (a, b))]
        if Counter(keys[0]) != Counter(keys[1]):
            return None
        ids = {k: i for i, k in enumerate(sorted(set(keys[0])))}
        stable = len(ids) == len(set(colors[0]))
        colors = [[ids[k] for k in key] for key in keys]
        if stable:
            break
    image, used = {}, set()
    def match():
        if len(image) == a.n:
            return dict(image)
        best, choices = None, None
        for u in range(a.n):
            if u in image:
                continue
            targets = [v for v in range(b.n) if v not in used
                       and colors[0][u] == colors[1][v]
                       and all((i in a.adj[u]) == (j in b.adj[v])
                               for i, j in image.items())]
            if not targets:
                return None
            if choices is None or len(targets) < len(choices):
                best, choices = u, targets
        for v in choices:
            image[best] = v
            used.add(v)
            answer = match()
            if answer is not None:
                return answer
            del image[best]
            used.remove(v)
        return None
    answer = match()
    if answer is not None:
        assert len(set(answer.values())) == a.n
        for u, v in answer.items():
            assert a.cap[u] == b.cap[v]
            assert {answer[i] for i in a.adj[u]} == b.adj[v]
    return answer


def marked_leaf_test(a):
    tips = [i for i in range(a.n) if a.cap[i]]
    if len(tips) != a.d or any(a.adj[i].intersection(tips) for i in tips):
        return 0
    # A surviving cycle must use the new root since the inside reference is clean.
    # Its two surviving incidences delete to a simple path of 2, 6 or 14 edges.
    def has_path(remaining):
        def extend(u, steps, seen):
            if steps in (2, 6, 14) and u in remaining:
                return True
            return steps < 14 and any(extend(v, steps + 1, seen | {v})
                                      for v in a.adj[u] if v not in seen)
        return any(extend(u, 0, {u}) for u in remaining)
    for x in tips:
        assert has_path(set(tips) - {x})
    return len(tips)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('bank', type=Path)
    ap.add_argument('raw', type=Path)
    args = ap.parse_args()
    parts = [Part(row) for row in args.bank.read_text().splitlines()]
    by_key = defaultdict(list)
    for k, a in enumerate(parts):
        assert all(bijection(a, parts[j]) is None for j in by_key[a.key])
        by_key[a.key].append(k)
    bases = {i for i, a in enumerate(parts) if a.n == 1}
    assert {parts[i].d for i in bases} == {3, 4, 5, 6}
    matched = Counter()
    for row in args.raw.read_text().splitlines():
        a = Part(row)
        witnesses = [j for j in by_key[a.key] if bijection(a, parts[j]) is not None]
        assert len(witnesses) == 1
        matched[witnesses[0]] += 1
    assert set(matched) | bases == set(range(len(parts)))
    print('distinct boundary-colored physical representatives:', len(parts))
    print('complete physical bijections:', matched.total())
    print('singleton/assembled types:', len(bases), len(matched))
    marked = Counter()
    for index, a in enumerate(parts, 1):
        checks = marked_leaf_test(a)
        if checks:
            marked[a.d] += checks
            tips = {v for v in range(a.n) if a.cap[v]}
            count, pairs = Counter(), set()
            def count_cycles(start, u, path):
                length = len(path) + 1
                if length in (4, 8, 16) and u in tips and start < u:
                    count[length] += 1
                    pairs.add((start, u))
                if length < 16:
                    for v in a.adj[u] - path:
                        count_cycles(start, v, path | {v})
            for u in tips:
                count_cycles(u, u, {u})
            assert 2 * len(pairs) == a.d * (a.d - 1)
            print('completed model, one-based bank row/d/order/cycles 4,8,16:',
                  index, a.d, a.n + 1, [count[n] for n in (4, 8, 16)])
    print('marked edge tests at a feasible adjacent root:', sorted(marked.items()))


if __name__ == '__main__':
    main()
