"""Generate a local LRAT contradiction for each physical end-turn pattern.

Generation needs CaDiCaL. Checking the saved proofs needs only Python.
The variables say that a donor offers a path near its lower or upper scale.
"""
import argparse
import itertools
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

OFFSETS = tuple(range(-6, 3))
LABELS = tuple(itertools.product((1, 2), OFFSETS))
CHOICES = ((0,), (1,), (2,), (-1, -2), (-3, -4, -5, -6))
LOCATIONS = range(6)
HERE = Path(__file__).resolve().parent
OUT = HERE / "three_stage_avoidance.json"


def label(slot, tier, offset):
    return 1 + 18 * slot + 9 * (tier - 1) + (offset + 6)


def unlabel(lit):
    slot, rem = divmod(abs(lit) - 1, 18)
    tier, offset = divmod(rem, 9)
    return slot, tier + 1, offset - 6


def input_clause_valid(clause, left, right):
    """Classify a single input directly by the corresponding graph operation."""
    if not clause or len(set(clause)) != len(clause):
        return False
    if any(not 1 <= abs(z) <= 108 for z in clause):
        return False
    points = [unlabel(z) for z in clause]
    slots = sorted(i for i, _, _ in points)
    if all(z > 0 for z in clause):
        return len(set(slots)) == 1 and any(
            set(clause) == {label(slots[0], t, o) for t in (1, 2) for o in ds}
            for ds in CHOICES)
    if not all(z < 0 for z in clause) or len(slots) != len(set(slots)):
        return False
    tiers = sum(t for _, t, _ in points)
    offset = sum(o for _, _, o in points)
    if len(slots) == 3:
        # The omitted triple offers exact positive compensations 2,...,6.
        return tiers == 4 and 2 <= -left-right-offset <= 6
    if len(slots) not in (2, 4, 6):
        return False
    lo, hi = slots[0], slots[-1]
    if lo % 2 or hi % 2 != 1 or slots != list(range(lo, hi+1)):
        return False
    turn = (left if lo == 0 else 1) + (right if hi == 5 else 1)
    return tiers in (2, 4, 8) and offset + turn == 0


def small_clauses(left, right):
    clauses = []
    for i in LOCATIONS:
        for ds in CHOICES:
            clauses.append(tuple(label(i, t, o) for t in (1, 2) for o in ds))
    for length in (2, 4):
        for start in range(0, 7-length, 2):
            slots = tuple(range(start, start+length))
            turn = (left if start == 0 else 1) + (right if slots[-1] == 5 else 1)
            for tier in (1, 2):
                for ds in itertools.product(OFFSETS, repeat=length-1):
                    end = -turn-sum(ds)
                    if end in OFFSETS:
                        clauses.append(tuple(-label(i,tier,o) for i,o in zip(slots,ds+(end,))))
    for slots in itertools.combinations(LOCATIONS, 3):
        for levels in ((1,1,2),(1,2,1),(2,1,1)):
            for ds in itertools.product(OFFSETS, repeat=3):
                if 2 <= -left-right-sum(ds) <= 6:
                    clauses.append(tuple(-label(i,t,o) for i,t,o in zip(slots,levels,ds)))
    return clauses


def six_arm_clause(model, left, right):
    menus = [[(t,o) for t,o in LABELS if label(i,t,o) in model] for i in LOCATIONS]
    for choices in itertools.product(*menus):
        if sum(t for t,_ in choices) == 8 and sum(o for _,o in choices) + left + right == 0:
            return tuple(-label(i,t,o) for i,(t,o) in enumerate(choices))
    raise AssertionError(f"surviving physical labels {menus}")


def compact_refutation(inputs, output):
    """Keep the transitive LRAT dependencies of the empty clause and renumber."""
    base = len(inputs)
    derived = {}
    empty = None
    for line in output.splitlines():
        words = line.split()
        if not words or words[1] == "d":
            continue
        terms = list(map(int, words))
        ident = terms[0]
        first = terms.index(0, 1)
        clause = terms[1:first]
        hints = terms[first+1:-1]
        assert terms[-1] == 0 and min(hints, default=1) > 0, "expected RUP-only proof"
        derived[ident] = clause, hints
        if not clause:
            empty = ident
            break
    assert empty is not None
    todo, used = [empty], set()
    while todo:
        i = todo.pop()
        if i in used:
            continue
        used.add(i)
        if i > base:
            todo.extend(derived[i][1])
    names = {k:i for i,k in enumerate(sorted(used), start=1)}
    orig = [inputs[i-1] for i in sorted(used) if i <= base]
    proof = [[derived[i][0], [names[j] for j in derived[i][1]]]
             for i in sorted(used) if i > base]
    return {"inputs": orig, "proof": proof}


def generate(cadical, left, right):
    clauses = small_clauses(left, right)
    with tempfile.TemporaryDirectory() as temp:
        cnf, lrat = Path(temp)/"instance.cnf", Path(temp)/"proof.lrat"
        while True:
            cnf.write_text(f"p cnf 108 {len(clauses)}\n" +
                           "".join(" ".join(map(str,c))+" 0\n" for c in clauses))
            proc = subprocess.run([cadical, "-q", "--lrat", "--no-binary", str(cnf), str(lrat)],
                                  text=True, stdout=subprocess.PIPE, check=False)
            if proc.returncode == 20:
                return compact_refutation(clauses, lrat.read_text())
            assert proc.returncode == 10, proc.stdout
            model = {int(x) for line in proc.stdout.splitlines() if line.startswith("v ")
                     for x in line.split()[1:] if int(x)>0}
            clauses.append(six_arm_clause(model,left,right))


def check_proof(instance, left, right):
    """Check each learned clause by reverse unit propagation, then the empty clause."""
    clauses = [[]] + instance["inputs"]
    for clause in clauses[1:]:
        assert input_clause_valid(clause,left,right), (left,right,clause)
    for clause, hints in instance["proof"]:
        assigned = set(-lit for lit in clause)
        assert not any(-lit in assigned for lit in assigned)
        conflict = False
        for j in hints:
            assert 0 < j < len(clauses)
            old = clauses[j]
            assert not any(lit in assigned for lit in old)
            remaining = [lit for lit in old if -lit not in assigned]
            if not remaining:
                conflict = True
                break
            assert len(remaining)==1
            assigned.add(remaining[0])
        assert conflict
        clauses.append(clause)
    assert clauses[-1] == [] and instance["proof"]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--generate", action="store_true")
    ap.add_argument("--cadical", default=shutil.which("cadical"))
    args=ap.parse_args()
    cases=((0,0),(0,1),(1,1))
    if args.generate:
        assert args.cadical, "specify the CaDiCaL executable"
        data = {f"{a}{b}":generate(args.cadical,a,b) for a,b in cases}
        OUT.write_text(json.dumps(data,separators=(",",":"))+"\n")
    data=json.loads(OUT.read_text())
    for a,b in cases:
        entry=data[f"{a}{b}"]
        check_proof(entry,a,b)
        print(f"turns {a},{b}: {len(entry['inputs'])} physical clauses, "
              f"{len(entry['proof'])} RUP deductions, empty clause verified")


if __name__ == "__main__":
    main()
