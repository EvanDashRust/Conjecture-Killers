"""Exhaust the six labelled slots of a hexagon, using integer perimeters."""
from collections import Counter
from itertools import product


def perimeter(word, selected):
    lengths = [word[i] for i in selected]
    if 0 in lengths:
        return None
    shared = sum((i + 1) % 6 in selected for i in selected)
    return 6 + sum(length - 2 for length in lengths) - 2 * shared


def run():
    counts = Counter()
    for word in product((5, 6, 7, 0), repeat=6):
        if any(word[i] == word[i-1] == 5 for i in range(6)):
            counts['pentagon pair'] += 1
            continue
        if 34 * word.count(5) + 17 * word.count(7) - 54 * word.count(0) <= -6:
            counts['negative charge'] += 1
            continue
        for mask in range(64):
            chosen = {i for i in range(6) if mask >> i & 1}
            length = perimeter(word, chosen)
            if length in (8, 16):
                counts[f'boundary {length}'] += 1
                break
        else:
            raise AssertionError(word)
    for key, count in sorted(counts.items()):
        print(key, count)
    print('labelled words', sum(counts.values()))
    assert sum(counts.values()) == 4096


if __name__ == '__main__':
    run()
