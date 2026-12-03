"""Finite checks for the physical double switch and the weak-order split."""
from collections import Counter
from itertools import permutations, product
import json


def orientation(heights):
    a, b, c, d = heights
    if b < a < d < c:
        return 1
    if b > a > d > c:
        return -1
    return 0


def check_split(word):
    size = len(word)
    freq = Counter(word)
    # Exact integer versions of the two stopping conditions; use repeated
    # copies to exercise the large-word split on words of small alphabets.
    if max(freq.values()) * 16 >= size or size < 32:
        return False
    count = 0
    for cut in sorted(freq):
        count += freq[cut]
        if 2 * count >= size:
            break
    cells = {(i, j): [] for i in range(2) for j in range(2)}
    for i, height in enumerate(word):
        cells[i >= size // 2, height > cut].append(height)
    major = max(cells, key=lambda cell: len(cells[cell]))
    other = (1-major[0], 1-major[1])
    a, b = sorted((major, other))
    assert min(len(cells[a]), len(cells[b])) * 16 >= size
    sign = 1 if a[1] < b[1] else -1
    bad = []
    for cell in (a, b):
        vals = cells[cell]
        bad.append(next(((x, y) for x, y in zip(vals, vals[1:])
                         if sign * (x-y) > 0), None))
    if all(bad):
        assert orientation(bad[0] + bad[1]) == sign
    return True


def rail(name, start, stop):
    step = 1 if start <= stop else -1
    return [(name, i) for i in range(start, stop+step, step)]


def join(*pieces):
    path = list(pieces[0])
    for tail in pieces[1:]:
        assert path[-1] == tail[0]
        path.extend(tail[1:])
    return path


def switch_test(pattern, lengths):
    top = [3, 13, 23, 33]
    bottom = [3+5*rank for rank in pattern]
    if orientation(pattern) < 0:
        bottom = [25-j for j in bottom]
    spokes = []
    for i, length in enumerate(lengths):
        spokes.append([("P", top[i])] + [(str(i), j) for j in range(1, length)] +
                      [("Q", bottom[i])])
    P, Q = rail("P", 0, 40), rail("Q", 0, 30)
    paths = (
        join(rail("P", 0, top[0]), spokes[0], rail("Q", bottom[0], bottom[3]),
             spokes[3][::-1], rail("P", top[3], 40)),
        join(rail("Q", 0, bottom[1]), spokes[1][::-1], rail("P", top[1], top[2]),
             spokes[2], rail("Q", bottom[2], 30)),
    )
    edges = {frozenset(e) for path in [P, Q]+spokes for e in zip(path, path[1:])}
    assert not (set(paths[0]) & set(paths[1]))
    for old, new in zip((P, Q), paths):
        assert (old[0], old[-1]) == (new[0], new[-1])
        assert len(set(new)) == len(new)
        assert all(frozenset(e) in edges for e in zip(new, new[1:]))
    savings = tuple(len(old)-len(new) for old, new in zip((P, Q), paths))
    assert sum(savings) > 0
    return savings


def main():
    switches = 0
    charges = set()
    for order in permutations(range(4)):
        if orientation(order):
            for lengths in product(range(1, 5), repeat=4):
                charges.add(switch_test(order, lengths))
                switches += 1
    from random import Random
    rng = Random(640301)
    words = [list(range(128)), list(range(128))[::-1], [3]*128]
    for _ in range(10000):
        word = [rng.randrange(64) for _ in range(200)]
        words.append(word)
    splits = sum(check_split(word) for word in words)
    assert splits > 8000
    return {"physical_switches_checked": switches,
            "distinct_individual_savings_vectors": len(charges),
            "median_split_words": len(words), "nontrivial_splits": splits,
            "seed": 640301}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
