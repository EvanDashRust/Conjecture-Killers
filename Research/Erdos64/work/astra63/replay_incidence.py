"""Rebuild Vivian 251–262 with optional 263 and 266 inputs, and the Astra incidence extension in a new directory.

Python 3.10+, git, exact Lean 4.38.0-rc1 and the pinned Mathlib cache.
Run with assertions on. This script is offline after the inputs have been supplied.
See IncidenceReplay.md for details, including provenance of the kernel checker.
"""
from pathlib import Path
import argparse
import hashlib
import os
import re
import subprocess


FANG = "96e26f1f10ba1de172888af933c39a299ab52c5a"
ML = "59eeb892afd065d2c2235b764388c2ea2f47e00b"
LEAN = "4b0b4e960f459d46bcc702df65fcda065cba602f"
MAIN = "008f7e3564681ba7a68a0846868b0821b83eb0ec"
NEXT = "c5cfad475a7b90d1e4f661f074c6eff17165cab9"
CAMPAIGN = "Research/Erdos64/Vivian_Campaign_2026-12-25/"
PROJECT = "problems/graph-theory/erdos-gyarfas/large-girth/lean4/"
HERE = Path(__file__).resolve().parent
ASTRA = ("AstraBranchChoice","AstraFourThree","AstraShared")
REPLAYS = ("audit.KernelReplay","VivianKernelReplay261","VivianKernelReplay262","AstraKernelReplay")


def git(repo,*args,stdin=None):
    return subprocess.check_output(["git",*args],cwd=repo,input=stdin)


def extract(repo,rev,folder,include,dest):
    # Read the precise Git bytes irrespective of sparse checkouts and autocrlf.
    tree = {}
    for line in git(repo,"ls-tree","-r",rev,"--",folder).decode().splitlines():
        h,path = line.split("\t")
        if include(path[len(folder):]):
            tree[path]=h.split()[2]
    request = "".join(h+"\n" for h in tree.values()).encode()
    raw = git(repo,"cat-file","--batch",stdin=request)
    offset = 0
    for path,sha in tree.items():
        j = raw.index(b"\n",offset)
        obj,ty,n = raw[offset:j].split()
        content = raw[j+1:j+1+int(n)]
        offset = j+2+int(n)
        assert ty==b"blob" and obj.decode()==sha
        assert hashlib.sha1(b"blob "+n+b"\x00"+content).hexdigest()==sha
        name = path[len(folder):] if folder==PROJECT else path.split("/")[-1]
        target = dest/name
        assert not target.exists() and target.resolve().is_relative_to(dest)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(content)
    return len(tree)


def prepare(repo,fang,src):
    n = extract(fang,FANG,PROJECT,
                lambda p:p in ("Main.lean","AuditCheck.lean","audit/IndependentCheck.lean",
                               "audit/KernelReplay.lean") or
                (p.startswith("TheoremC/") and p.endswith(".lean")),src)
    assert n==15,n
    n = extract(repo,MAIN,CAMPAIGN,lambda p:re.fullmatch(
        r"Lean(25[1-9]|26[01])[^/]*/[^/]+\.lean",p),src)
    assert n==129,n
    n = extract(repo,NEXT,CAMPAIGN,lambda p:re.fullmatch(r"Lean262/[^/]+\.lean",p),src)
    assert n==3,n
    for m in ASTRA:
        name = m+".lean"
        (src/name).write_bytes((HERE/name).read_bytes().replace(b"\r\n",b"\n"))
    return combined(src)


def combined(src):
    # Use the published metaprogram. Only the imports, roots, and receipt label change.
    x=(src/"VivianKernelReplay261.lean").read_text(encoding="utf8")
    y=(src/"VivianKernelReplay262.lean").read_text(encoding="utf8")
    start="  let roots := ["
    end="  let deps := collectDeps env roots"
    assert x.count(start)==y.count(start)==x.count(end)==y.count(end)==1
    extra=y.split(start,1)[1].split(end,1)[0].strip()
    assert extra.endswith("]")
    extra=extra[:-1].rstrip().rstrip(",")
    roots=["Erdos64.branchSubset","Erdos64.restrictedCard","Erdos64.branchBudget",
           "Erdos64.thinFour","Erdos64.minimum_forbids_four_three_incidence",
           "Erdos64.twoChoices","Erdos64.sharedAtCore","Erdos64.internalSharedBudget"]
    x="import AstraShared\nimport VivianModularLedger262\nimport VivianTruncatedPocket262\n"+x
    x=x.replace(start,start+", ".join(chr(96)*2+r for r in roots)+", "+extra+",\n    ")
    x=x.replace("Mathlib+TheoremC+Main","Mathlib+Fangtang+Vivian+Astra")
    (src/"AstraKernelReplay.lean").write_bytes(x.encode("utf8"))
    return roots


def extended(src,oldroots):
    # Keep the original 261 modules for the later graph results.
    base=(src/"AstraKernelReplay.lean").read_text(encoding="utf8")
    new=(src/"VivianKernelReplay263.lean").read_text(encoding="utf8")
    start="  let roots := ["
    end="  let deps := collectDeps env roots"
    assert new.count(start)==new.count(end)==1
    extra=new.split(start,1)[1].split(end,1)[0].strip()
    assert extra.endswith("]")
    extra=extra[:-1].rstrip().rstrip(",")
    added=["Erdos64.BinaryIncidence."+s for s in
           ("select","selectPairs","singleExceptionImpossible","capacity","physicalCapacity",
            "paidBound","charge","weakAtLeastTwo","twoWeak")]
    result="import AstraLinearPocket\nimport VivianPhysicalIncidence263\nimport VivianTwoDefectPocket263\n"+base
    result=result.replace(start,start+", ".join(chr(96)*2+r for r in added)+", "+extra+",\n    ")
    (src/"AstraAllKernelReplay.lean").write_bytes(result.encode("utf8"))
    return oldroots+added


def factor_roots(src,roots):
    # Extend the preceding cone with the Hall and weighted degree arguments.
    base=(src/"AstraAllKernelReplay.lean").read_text(encoding="utf8")
    hall=(src/"VivianKernelReplay266.lean").read_text(encoding="utf8")
    begin="  let roots := ["
    end="  let deps := collectDeps env roots"
    assert hall.count(begin)==hall.count(end)==base.count(begin)==1
    group=hall.split(begin,1)[1].split(end,1)[0].strip()
    assert group.endswith("]")
    extra=group[:-1].rstrip().rstrip(",")
    added=["Erdos64.BinaryIncidence."+s for s in
           ("contactBudget","cutQuota","crossOverlap","quotaAllCuts",
            "allArcs","sideHall","claimArcs","separateChoices","directedQuota",
            "halfDegree","hostHalf","removeAnyVertex")]
    result="import AstraHalfFactor\n"+base
    result=result.replace(begin,begin+", ".join(chr(96)*2+r for r in added)+", "+extra+",\n    ")
    (src/"AstraFactorKernelReplay.lean").write_bytes(result.encode("utf8"))
    return roots+added


def order(src,ml):
    files = {".".join(p.relative_to(src).with_suffix("").parts):p for p in src.rglob("*.lean")}
    ordered = []
    def go(m):
        if m in ordered:
            return
        for d in re.findall(r"^import\s+([\w.]+)",files[m].read_text(encoding="utf8"),re.M):
            if d in files:
                go(d)
            elif d.startswith("Mathlib."):
                o=ml/".lake/build/lib/lean"/Path(*d.split(".")).with_suffix(".olean")
                assert o.exists(),o
            else:
                assert d in ("Lean","Std"),d
        ordered.append(m)
    for t in ("Main","AuditCheck","audit.IndependentCheck",*REPLAYS):
        go(t)
    return {m:files[m] for m in ordered}


def summary(src,logs,modules,roots):
    manifest=hashlib.sha256()
    for m in sorted(modules):
        manifest.update((m+"\n").encode())
        manifest.update(hashlib.sha256(modules[m].read_bytes()).digest())
    lines = ["Lean "+LEAN,"Mathlib "+ML,"Fangtang "+FANG,"Vivian through 261 "+MAIN,
             "Vivian 262 "+NEXT,"Lean calls "+str(len(modules)),
             "SHA256 of ordered module name and digest records "+manifest.hexdigest()]
    if "AstraAllKernelReplay" in modules:
        lines.append("Vivian 263 additions 44748a3f513f69bc74d1970479f7d0352e53efd3")
    if "AstraFactorKernelReplay" in modules:
        lines.append("Vivian 266 Hall 4bb6c96dbdddaffabb68f992bd802900b4f7fb4b")
    for m in ASTRA:
        lines.append(m+" "+hashlib.sha256((src/(m+".lean")).read_bytes()).hexdigest())
        data=(logs/(m+".log")).read_text(encoding="utf8")
        lines.extend(s for s in data.splitlines() if "depends on axioms" in s)
    for m in REPLAYS:
        text=(logs/(m+".log")).read_text(encoding="utf8")
        assert "KERNEL REPLAY SUCCEEDED" in text and "sorryAx" not in text
        assert "Unsafe/partial constants in transitive closure (0)" in text
        assert "#[propext, Classical.choice, Quot.sound]" in text
        if m==REPLAYS[-1]:
            assert all(name in text for name in roots)
        lines.append(m)
        lines.extend(s for s in text.splitlines() if s.startswith(
            ("Axioms in transitive","Unsafe/partial constants in","KERNEL REPLAY SUCCEEDED")))
    assert all((logs/(m+".log")).is_file() for m in modules)
    return "\n".join(lines)+"\n"


def run():
    global REPLAYS, ASTRA
    parser=argparse.ArgumentParser()
    parser.add_argument("--mathlib",type=Path,required=True)
    parser.add_argument("--fang",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--lean",type=Path,required=True,help="Pinned Lean binary")
    parser.add_argument("--prepare-only",action="store_true")
    parser.add_argument("--capacity",action="store_true",help="Also run the 263 and linear pocket extensions")
    parser.add_argument("--factor",action="store_true",help="Include capacity, Vivian 266 and half factors")
    a=parser.parse_args()
    if a.factor:
        a.capacity=True
        ASTRA+=("AstraFactorCuts","AstraFactorHall","AstraDirectedQuota","AstraHalfFactor")
    if a.capacity:
        ASTRA+=("AstraBinary","AstraSelectPairs","AstraCapacity","AstraLinearPocket")
        REPLAYS+=("VivianKernelReplay263","AstraAllKernelReplay")
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    root=a.work.resolve()
    ml=a.mathlib.resolve()
    lean=a.lean.resolve()
    assert git(ml,"rev-parse","HEAD").decode().strip()==ML
    version=subprocess.check_output([str(lean),"--version"]).decode()
    assert LEAN in version and "4.38.0-rc1" in version
    print(version.strip(),flush=True)
    root.mkdir(parents=True,exist_ok=False)
    src=root/"source"
    logs=root/"log"
    src.mkdir()
    logs.mkdir()
    repo=Path(git(HERE,"rev-parse","--show-toplevel").decode().strip())
    roots=prepare(repo,a.fang.resolve(),src)
    if a.capacity:
        n=extract(repo,"44748a3f513f69bc74d1970479f7d0352e53efd3",CAMPAIGN,
                  lambda p:re.fullmatch(r"Lean263/[^/]+263\.lean",p),src)
        assert n==8,n
        roots=extended(src,roots)
    if a.factor:
        n=extract(repo,"4bb6c96dbdddaffabb68f992bd802900b4f7fb4b",CAMPAIGN,
                  lambda p:re.fullmatch(r"Lean266/[^/]+266\.lean",p),src)
        assert n==2,n
        REPLAYS+=("VivianKernelReplay266","AstraFactorKernelReplay")
        roots=factor_roots(src,roots)
    mods=order(src,ml)
    print("Checked inputs for",len(mods),"modules",flush=True)
    if a.prepare_only:
        return
    paths=[src,ml/".lake/build/lib/lean"]
    paths.extend(p/".lake/build/lib/lean" for p in sorted((ml/".lake/packages").iterdir()) if p.is_dir())
    env=dict(os.environ, LEAN_PATH=os.pathsep.join(str(p) for p in paths))
    for idx,(m,f) in enumerate(mods.items(),1):
        local=f.relative_to(src)
        flags=[] if m in REPLAYS else ["-o",str(local.with_suffix(".olean"))]
        p=subprocess.run([str(lean),"-j2",*flags,str(local)],cwd=src,env=env,
                         stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (logs/(m+".log")).write_bytes(p.stdout)
        if p.returncode or b"sorryAx" in p.stdout or b"declaration uses 'sorry'" in p.stdout:
            raise RuntimeError("Check log for "+m)
        print(idx,m,flush=True)
    report=summary(src,logs,mods,roots)
    (root/"replay.txt").write_bytes(report.encode())
    print(report)
    expected="capacity_kernel.txt" if a.capacity else "incidence_kernel.txt"
    if a.factor:
        expected="factor_kernel.txt"
    assert report==(HERE/expected).read_text(encoding="utf8")


if __name__=="__main__":
    run()
