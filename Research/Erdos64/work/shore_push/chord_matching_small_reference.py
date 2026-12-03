"""Independent complete-matching control of the shortening census up to 12 sites."""

from collections import deque
from itertools import combinations
import json
from pathlib import Path


def pairings(sites):
    if not sites:
        yield []
        return
    first, *tail = sites
    for index, second in enumerate(tail):
        if second == first + 1:
            continue
        for later in pairings(tail[:index] + tail[index + 1:]):
            yield [(first, second)] + later


def accepted(n, defects, chords):
    neighbors = [set() for _ in range(n)]
    for a, b in list(zip(range(n - 1), range(1, n))) + chords:
        neighbors[a].add(b)
        neighbors[b].add(a)
    if any(not any(a <= j < b for a, b in chords) for j in range(n - 1)):
        return False
    distances = {0: 0}
    pending = deque([0])
    while pending:
        x = pending.popleft()
        for y in neighbors[x] - distances.keys():
            distances[y] = distances[x] + 1
            pending.append(y)
    if distances[n - 1] < n - 1 - (n - defects) // 2:
        return False
    for root in range(n):
        paths = [(root,)]
        while paths:
            path = paths.pop()
            for y in neighbors[path[-1]]:
                if y == root and len(path) in (4, 8):
                    return False
                if y > root and y not in path and len(path) < 8:
                    paths.append(path + (y,))
    return True


def main():
    data = json.loads(Path(__file__).with_name("chord_matching_shortening.json").read_text())
    complete = checked_rows = 0
    for row in data:
        n, defects = row["k"], row["defects"]
        if n > 12:
            continue
        witnesses = []
        for holes in combinations(range(1, n - 1), defects):
            for chords in pairings([v for v in range(n) if v not in holes]):
                complete += 1
                if accepted(n, defects, chords):
                    witnesses.append(chords)
        assert len(witnesses) == row["matches"]
        if witnesses:
            assert witnesses == [[tuple(c) for c in row["witness"]]]
        checked_rows += 1
    print(f"Matched {checked_rows} rows from {complete:,} complete labeled matchings.")


if __name__ == "__main__":
    main()
