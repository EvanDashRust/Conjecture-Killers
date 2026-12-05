"""Verify three-donor-stage cycles with certified nontrivial four-port turns.

For every small-cell profile the strict order requirement remains at the raw
group level. A retained refutation may serve many profile tuples. Checking the
compressed certificate uses only Python's standard library.
"""
import argparse
from functools import lru_cache
import gzip
import itertools
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from three_stage_avoidance import compact_refutation

HERE = Path(__file__).resolve().parent
OUT = HERE / "three_stage_cells.json.gz"
END = [(0,), (1,), (2,3), (3,4), (2,4)]
# (same-side turns at left, at right, simultaneous disjoint through totals).
# The nonsymmetric orientations are also included.
INNER = [
    ((1,),(1,),(0,)),
    ((2,3),(2,3),(1,2)),
    ((3,4),(3,4),(3,4)),  # both U ends contain these
    ((2,3,5,6,7),(3,4,5,6,7),(4,5,6)),
    ((3,4,5,6,7),(2,3,5,6,7),(4,5,6)),
    ((2,4,5,6,7),(3,4,5,6,7),(3,4,5,6)),
    ((3,4,5,6,7),(2,4,5,6,7),(3,4,5,6)),
]
REV = (0,1,2,4,3,6,5)
CHOICES = ((0,), (1,), (2,), (-1,-2), (-3,-4,-5,-6), tuple(range(-14,-4)))
OFFSETS = range(-14,3)
LABELS = tuple(itertools.product((1,2), OFFSETS))
N = 204
GROUP = [(k,) for k in range(2,7)]
for saved in range(3):
    for lo,hi in ((2,3),(4,7),(6,15)):
        GROUP.append(tuple(range(3-hi+saved,4-lo+saved)))


def label(i,t,o):
    return 1 + 34*i + 17*(t-1) + o+14


def unlabel(lit):
    i,r=divmod(abs(lit)-1,34)
    t,o=divmod(r,17)
    return i,t+1,o-14


def all_cases():
    for a,i,j,b in itertools.product(range(5),range(len(INNER)),range(len(INNER)),range(5)):
        if (a,i,j,b) <= (b,REV[j],REV[i],a):
            yield a,i,j,b


def costs(case):
    l,i,j,r=case
    cells=[((),END[l],()),INNER[i],INNER[j],(END[r],(),())]
    result={}
    for a,b in itertools.combinations(range(4),2):
        result[a,b] = {sum(choices) for choices in itertools.product(
            cells[a][1], cells[b][0], *(cells[m][2] for m in range(a+1,b)))}
    return result


@lru_cache(maxsize=None)
def classify(clause):
    """Classify index, tier and offset independent of the cell profile."""
    if not clause or len(set(clause))!=len(clause) or any(not 1<=abs(z)<=N for z in clause):
        return None
    pts=[unlabel(z) for z in clause]
    slots=sorted(i for i,t,o in pts)
    if all(z>0 for z in clause):
        if len(set(slots))==1 and any(
            set(clause)=={label(slots[0],t,o)for t in(1,2)for o in ds} for ds in CHOICES):
            return ("positive",)
        return None
    if not all(z<0 for z in clause) or len(slots)!=len(set(slots)):
        return None
    tiers=sum(t for i,t,o in pts)
    total=sum(o for i,t,o in pts)
    if len(slots)==3 and tiers==4:
        return ("triple",total)
    if len(slots) not in (2,4,6) or tiers not in (2,4,8):
        return None
    lo,hi=slots[0],slots[-1]
    if lo%2 or hi%2!=1 or slots!=list(range(lo,hi+1)):
        return None
    return ("cycle",lo//2,hi//2+1,-total)


def conditions(case):
    t=costs(case)
    out={("positive",)}
    for (a,b),h in t.items():
        out.update(("cycle",a,b,z) for z in h)
    for f in range(-42,7):
        if any(all(-f-z in t[0,3] for z in group) for group in GROUP):
            out.add(("triple",f))
    return out


def positives():
    return [tuple(label(i,t,o) for t in (1,2) for o in ds) for i in range(6) for ds in CHOICES]


def prune_model(model):
    menus=[]
    for i in range(6):
        menu=set()
        for ds in CHOICES:
            if any(o in ds for t,o in menu):
                continue
            opts=[(t,o)for t in(1,2)for o in ds if label(i,t,o)in model]
            assert opts
            menu.add(opts[0])
        menus.append(sorted(menu))
    return menus


def violated(menus,c):
    found=[]
    groups=[s for n in (2,4,6) for s in (tuple(range(a,a+n))for a in range(0,7-n,2))]
    groups+=list(itertools.combinations(range(6),3))
    for slots in groups:
        for tuples in itertools.product(*(menus[i] for i in slots)):
            tiers=sum(t for t,o in tuples)
            total=sum(o for t,o in tuples)
            if len(slots)==3:
                use=tiers==4 and ("triple",total) in c
            else:
                use=tiers in(2,4,8) and ("cycle",slots[0]//2,slots[-1]//2+1,-total) in c
            if use:
                found.append(tuple(-label(i,t,o) for i,(t,o) in zip(slots,tuples)))
    return found


def make_proof(cadical,case,c,known):
    clauses=positives()+[q for q in known if q[0]<0 and classify(q) in c]
    with tempfile.TemporaryDirectory() as temp:
        cnf,lrat=Path(temp)/"cell.cnf",Path(temp)/"proof.lrat"
        for attempt in itertools.count():
            cnf.write_text(f"p cnf {N} {len(clauses)}\n"+
                           "".join(" ".join(map(str,q))+" 0\n" for q in clauses))
            proc=subprocess.run([cadical,"-q","--lrat","--no-binary",str(cnf),str(lrat)],
                                stdout=subprocess.PIPE,text=True)
            if proc.returncode==20:
                return compact_refutation(clauses,lrat.read_text())
            assert proc.returncode==10,proc.stdout
            model={int(x)for l in proc.stdout.splitlines()if l.startswith("v ")
                   for x in l.split()[1:]if int(x)>0}
            menus=prune_model(model)
            fail=violated(menus,c)
            if not fail:
                return {"model":menus}
            clauses.extend(fail)


def verify_rup(entry):
    rows=[[]]+entry["inputs"]
    for clause,hints in entry["proof"]:
        truth=set(-z for z in clause)
        assert not any(-z in truth for z in truth)
        for i in hints:
            assert 0<i<len(rows) and not any(z in truth for z in rows[i])
            unresolved=[z for z in rows[i] if -z not in truth]
            if not unresolved:
                break
            assert len(unresolved)==1
            truth.add(unresolved[0])
        else:raise AssertionError("No unit-propagation conflict")
        rows.append(clause)
    assert entry["proof"] and not rows[-1]


def physical_catalog():
    """Replay only the small independent catalogs of eligible tip arrangements."""
    from check_primitive_torso import BASE, find_cycle, sites, unpack
    from serial_turn_check import routes
    seen=set()
    for n in (6,8,10):
        for token in (BASE/f"cub{n:02}.g6").read_bytes().splitlines():
            g=unpack(token)
            for s,t in itertools.combinations(range(n),2):
                if not g[s] >> t & 1:
                    continue
                ban=(1<<s)|(1<<t)
                a,b=(tuple(sites(g[x]&~ban)) for x in (s,t))
                if len(set(a+b))<3 or find_cycle(g,ban):
                    continue
                paths=[routes(g,v,w,ban) for v in a for w in b]
                if not all(paths):
                    continue
                d=[min(h for _,h in row) for row in paths]
                f=[max(h for _,h in row) for row in paths]
                m,q=sorted((d[0]+d[3],d[1]+d[2]))
                cost=max(f[0]+f[3],f[1]+f[2])-2*m-2
                if cost not in (2,4,6) or q>cost+2:
                    continue
                left,right=({h for _,h in routes(g,*side,ban)} for side in (a,b))
                through={i+j for u,v in ((0,3),(1,2)) for (p,i),(r,j)
                         in itertools.product(paths[u],paths[v]) if not p&r}
                assert any(set(l)<=left and set(r)<=right and set(k)<=through
                           for l,r,k in INNER)
                assert all(any(set(opts)<=turn for opts in END)for turn in(left,right))
                seen.add((cost,*sorted((tuple(sorted(left)),tuple(sorted(right)))),
                          tuple(sorted(through))))
    for cost,left,right,through in sorted(seen):
        print(f"charge {cost} turns {left}/{right}, simultaneous through totals {through}")
    assert len(seen)==6

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--generate",action="store_true")
    ap.add_argument("--physical",action="store_true",help="also replay the small marked-cap geometry")
    ap.add_argument("--cadical",default=shutil.which("cadical"))
    args=ap.parse_args()
    if args.physical:
        physical_catalog()
    cases=list(all_cases())
    rules={q:conditions(q) for q in cases}
    if args.generate:
        todo=set(cases)
        cert=[]
        known=set()
        while todo:
            case=min(todo)
            item=make_proof(args.cadical,case,rules[case],sorted(known))
            if "model" in item:
                item["case"]=case
                todo.remove(case)
            else:
                sig={classify(tuple(q)) for q in item["inputs"]}
                assert None not in sig and sig<=rules[case]
                todo={q for q in todo if not sig<=rules[q]}
                known.update(tuple(c)for c in item["inputs"])
            cert.append(item)
            print(f"{tuple(case)}: {len(todo)} cases remain, {len(cert)} witnesses",flush=True)
        with gzip.open(OUT,"wt",encoding="utf-8") as f:
            json.dump(cert,f,separators=(",",":"))
    with gzip.open(OUT,"rt",encoding="utf-8") as f:
        cert=json.load(f)
    covered=set()
    controls=set()
    for item in cert:
        if "model" in item:
            case=tuple(item["case"])
            menus=item["model"]
            assert all(any(o in d for _,o in menu)for menu in menus for d in CHOICES)
            assert not violated(menus,rules[case])
            controls.add(case)
        else:
            verify_rup(item)
            sig={classify(tuple(q)) for q in item["inputs"]}
            assert None not in sig
            covered.update(q for q in cases if sig<=rules[q])
    assert not covered&controls and covered|controls==set(cases)
    print(f"{len(cases)} oriented profiles up to reversal; {len(covered)} refuted; "
          f"{len(controls)} abstract controls")
    if controls:
        print("Controls",sorted(controls))
    print(f"{len(cert)-len(controls)} distinct reverse-unit proofs replayed")


if __name__=="__main__":
    main()

