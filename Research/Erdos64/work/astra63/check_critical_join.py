"""The supplementary rows from critical_join.md."""
from collections import Counter
from itertools import product
import sys
from check_disjoint_positive import search


def run(audit):
    for p in range(7, 11):
        counts = Counter()
        outputs = set()
        for fc, fd in product((1, 2), repeat=2):
            for u in range(p-3, p+2):
                search(fc, fd, u, p, counts, outputs, audit, visits=True)
        print("p", p, counts, "outputs", len(outputs), flush=True)
        assert counts["degree complete"] == 0 and not outputs


if __name__ == "__main__":
    run("--audit" in sys.argv)
