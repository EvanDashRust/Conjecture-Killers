"""Extra validation of P22, P17, P16, P15 and P14 replay logs. Run only after both replays exit cleanly."""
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
masks, trees, open_count = {22: (12211, 380, 63), 17: (23655, 14310, 7338),
                            16: (17733, 12014, 10263), 15: (12018, 8536, 10561),
                            14: (7334, 5439, 7872)}[N]


def lines(stem):
    p = base / (stem + ".log")
    print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)
    return p.read_text().splitlines()


leaves = Counter()


def residuals(tree):
    if tree[0] != "split":
        leaves[tree[0]] += 1
    if tree[0] == "split":
        assert tree[-1] and len({arm for arm, _ in tree[-1]}) == len(tree[-1])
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
if N == 15:
    classes = Counter()
    for row in p:
        reason = row.rsplit(" C ", 1)[-1]
        if reason.startswith("["):
            cycle = ast.literal_eval(reason)
            assert len(cycle) == len(set(cycle)) == 8
            k = sum(str(v).startswith("L") for v in cycle)
            reason = f"base C8 {k} labels"
        classes[reason] += 1
    assert classes == {"w distance": 157, "unequal forced labels": 31, "None": 8536,
                       "base C8 1 labels": 460, "base C8 2 labels": 2834}
    print("Initial P15 census", classes)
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
assert leaves["open"] == open_count
primary, audit = Counter(), Counter()
max_calls = total_calls = 0
for r in lines(prefix + "ports"):
    key, (ok, calls, ends) = result(r)
    assert ok is True and calls >= 1 and not ({"cap", "open"} & ends.keys())
    if N == 15:
        assert calls <= 12000 and ends and all(count >= 1 for count in ends.values())
    max_calls = max(max_calls, calls)
    total_calls += calls
    primary[key] += 1
ind = lines(f"p{N}_audit_independent")
assert ind[-1].startswith(f"Independent P{N} audit: {masks} ")
if N == 15:
    assert leaves == {"cycle": 101453, "contradiction": 149199, "degree": 45165, "open": 10561}
    tally = ast.literal_eval(ind[-1].split(" Counter(")[-1][:-1])
    joint = leaves.copy()
    joint["port degree"] = joint.pop("open")
    joint.update({k: v for k, v in classes.items() if k != "None"})
    assert joint == tally
    print("P15 degree leaves", leaves, "primary calls", total_calls, "max per leaf", max_calls)
for r in ind[:-1]:
    assert r.startswith("PORT ") and "UNRESOLVED" not in r
    key, trace = result(r[5:])
    complete(trace)
    audit[key] += 1
assert primary == audit == expected and expected.total() == open_count
print(f"P{N} matched {masks} masks, {trees} trees, {open_count} closed residuals ({len(expected)} distinct).")
