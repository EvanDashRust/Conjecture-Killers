"""Rooted uniform terminal-to-first-pole filters on the physical width-three catalogue."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path

from separator3_physical import dressed, signature

def main():
    rows = Counter()
    for row in json.loads(Path("separator3_physical_states.json").read_text()):
        for perm in permutations(range(3)):
            n, bare = dressed((row["size"], row["edges"]), perm)
            for mask in range(4):
                edges = bare + [(0, j+1) for j in range(2) if mask >> j & 1]
                if sum(0 in edge for edge in edges) < 2:
                    continue
                rows["degree eligible"] += 1
                s = signature(n, edges)
                if s is None:
                    rows["internal dyadic"] += 1
                    continue
                x, y = s[1][4], s[1][2]
                assert x and y
                if x == y and x.bit_count() == 1:
                    rows["uniform survivor"] += 1
                    print("survivor", n, perm, mask, x, y, edges)
                else:
                    rows["incompatible first-pole menus"] += 1
    print(dict(rows))
    assert rows["uniform survivor"] == 0
if __name__ == "__main__":
    main()
