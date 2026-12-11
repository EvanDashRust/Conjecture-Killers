"""Extra validation of P22 and P17 replay logs. Run only after both replays exit cleanly."""
import ast
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("run without -O")
N = int(sys.argv[1])
base = Path(sys.argv[2])
masks, trees, open_count = {22: (12211, 380, 63), 17: (23655, 14310, 7338)}[N]


def lines(stem):
    p = base / (stem + ".log")
    print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)
    return p.read_text().splitlines()


def residuals(tree):
    if tree[0] == "split":
        for _, child in tree[-1]:
            yield from residuals(child)
    elif tree[0] == "open":
        yield tree[1:3]
    else:
        assert tree[0] in ("degree", "cycle", "contradiction")


def result(line):
    mask, row = line.split(" ", 1)
    # E, W and the trace are tuple literals separated by single spaces.
    e, w, t = row.split(") (", 2)
    return (int(mask), ast.literal_eval(e + ")"), ast.literal_eval("(" + w + ")")), ast.literal_eval("(" + t)


def complete(trace):
    if trace[0] == "forced":
        assert trace[2]
        for branch in trace[2]:
            complete(branch[-1])
    else:
        assert trace[0] in ("no possible incident edge", "cycle or inconsistent state"), trace


prefix = f"saturated_p{N}_"
p = lines(prefix + "probe")[1:]
ids = [int(r.split()[0]) for r in p]
assert len(ids) == len(set(ids)) == masks
assert {int(f"{x:0{N}b}"[::-1], 2) for x in ids} == set(ids)
pending = {int(r.split()[0]) for r in p if r.endswith(" C None")}
traversed = set()
expected = Counter()
for r in lines(prefix + "branches")[:-1]:
    m = re.fullmatch(r"(\d+) Counter\(.+?\) (.+)", r)
    ident = int(m[1])
    assert ident not in traversed
    traversed.add(ident)
    for e, w in residuals(ast.literal_eval(m[2])):
        expected[ident, e, w] += 1
assert pending == traversed and len(pending) == trees
primary, audit = Counter(), Counter()
for r in lines(prefix + "ports"):
    key, (ok, calls, ends) = result(r)
    assert ok is True and calls >= 1 and not ({"cap", "open"} & ends.keys())
    primary[key] += 1
ind = lines(f"p{N}_audit_independent")
assert ind[-1].startswith(f"Independent P{N} audit: {masks} ")
for r in ind[:-1]:
    assert r.startswith("PORT ") and "UNRESOLVED" not in r
    key, trace = result(r[5:])
    complete(trace)
    audit[key] += 1
assert primary == audit == expected and expected.total() == open_count
print(f"P{N} matched {masks} masks, {trees} trees, {open_count} closed residuals ({len(expected)} distinct).")
