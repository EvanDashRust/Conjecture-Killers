"""Standalone reverse-unit-propagation checker. No SAT library.

A proof with RAT-only steps is rejected. Deletions can be ignored since
all remaining clauses are consequences of the initial CNF.
"""
from pathlib import Path
import sys


def contradiction(clauses, assumptions):
    true = set(assumptions)
    if any(-t in true for t in true):
        return True
    while True:
        before = len(true)
        for c in clauses:
            if c & true:
                continue
            left = [x for x in c if -x not in true]
            if not left:
                return True
            if len(left) == 1:
                true.add(left[0])
        if len(true) == before:
            return False


def verify(prefix):
    clauses = []
    for line in Path(prefix+".cnf").read_text().splitlines():
        if line.startswith("p "):
            _, typ, n, m = line.split()
            assert typ == "cnf"
        elif line and not line.startswith("c"):
            row = list(map(int, line.split()))
            assert row.pop() == 0 and all(0 < abs(x) <= int(n) for x in row)
            clauses.append(set(row))
    assert len(clauses) == int(m)
    empty = False
    for line in Path(prefix+".drat").read_text().splitlines():
        if not line or line.startswith("d "):
            continue
        row = list(map(int, line.split()))
        assert row.pop() == 0 and 0 not in row
        assert contradiction(clauses, [-x for x in row]), row
        clauses.append(set(row))
        empty |= not row
    assert empty
    print("RUP verified", int(m), "input clauses,", len(clauses)-int(m), "derivations")


if __name__ == "__main__":
    verify(sys.argv[1])
