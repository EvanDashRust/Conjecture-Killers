"""Check the routing lemma on all subcubic tree shapes on at most eight ordinary sites.

All allowed stub-count choices are included, even when unused incidences made
an ordinary leaf in the chosen spanning tree. No external dependencies.
"""

from collections import Counter
from itertools import product


def canonical(tree):
    def rooted(v, parent):
        return "(" + "".join(sorted(rooted(w, v) for w in tree[v] if w != parent)) + ")"

    return min(rooted(root, -1) for root in range(len(tree)))


def next_trees(forest):
    results = {}
    for tree in forest:
        n = len(tree)
        for at, neighbors in enumerate(tree):
            if len(neighbors) < 3:
                aug = [list(v) for v in tree] + [[at]]
                aug[at].append(n)
                results[canonical(aug)] = aug
    return results.values()


def odd_subforest(tree, odd):
    # Independent construction by XOR of the specified root paths.
    parent = {0: -1}
    walk = [0]
    for v in walk:
        for w in tree[v]:
            if w not in parent:
                parent[w] = v
                walk.append(w)
    selected = set()
    for marked in odd:
        while marked != 0:
            selected.symmetric_difference_update({marked})
            marked = parent[marked]
    degree = [0] * len(tree)
    for v in selected:
        degree[v] += 1
        degree[parent[v]] += 1
    assert {v for v, d in enumerate(degree) if d % 2} == set(odd)
    return degree


def check():
    trees = [[[]]]
    cnt = Counter()
    for n in range(1, 9):
        for tree in trees:
            cnt["ordinary tree shapes"] += 1
            for stubs in product(*(range(4 - len(neighbors)) for neighbors in tree)):
                count = sum(stubs)
                if count < 2:
                    continue
                augmented = [v.copy() for v in tree]
                for v, number in enumerate(stubs):
                    for _ in range(number):
                        augmented[v].append(len(augmented))
                        augmented.append([v])
                leaves = list(range(n, n + count))
                if count % 2 == 0:
                    degree = odd_subforest(augmented, leaves)
                    assert all(d in (0, 2) for d in degree[:n])
                    assert all(degree[l] == 1 for l in leaves)
                    cnt["even assignments"] += 1
                else:
                    valid = []
                    for v in range(n):
                        degree = odd_subforest(augmented, [*leaves, v])
                        assert all(degree[l] == 1 for l in leaves)
                        assert all(degree[w] in (0, 2) for w in range(n) if w != v)
                        if degree[v] == 3:
                            valid.append(v)
                    assert len(valid) == (count - 1) // 2
                    cnt["odd assignments"] += 1
                    cnt["available tripod centers"] += len(valid)
        trees = next_trees(trees)
    for name, value in cnt.items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    check()

