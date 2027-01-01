"""Replay the Python calculations and optional Lean checks without writing
to the checked-in witnesses. Compare text after line-ending normalization.
"""
import argparse
import difflib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor


ROOT=Path(__file__).resolve().parent
CERTS={"DeficitCut":"check_lean","Separation":"check_separation_lean",
       "NestedCuts":"check_nested_lean","OddCuts":"check_odd_lean",
       "RailCounters":"check_rail_lean", "LinearSwitches":"check_switch_lean",
       "MidpointMass":"check_midpoint_lean","PairForest":"check_pair_lean"}


def compare(name,output):
    goal=(ROOT/(name+".txt")).read_text(encoding="utf-8-sig")
    fmt=lambda x: x.replace("\r\n","\n").strip()
    if fmt(output)!=fmt(goal):
        return False, "\n".join(difflib.unified_diff(
            fmt(goal).splitlines(),fmt(output).splitlines(),name,"current",lineterm=""))
    return True,""


def command(cmd,cwd):
    result=subprocess.run(cmd,cwd=cwd,env={**os.environ,"PYTHONUTF8":"1",
                          "OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"},
                          encoding="utf-8",capture_output=True,check=False)
    if result.returncode or result.stderr.strip():
        raise RuntimeError(result.stdout+result.stderr)
    return result.stdout


def step(task):
    try:
        if task in CERTS:
            outputs=[]
            for ver in ("4.33.1","4.36.0"):
                lean=["lean","+leanprover/lean4:v"+ver]
                out=command(lean+["--version"],ROOT)+command(lean+[task+".lean"],ROOT)
                if any(s in out for s in ("sorryAx","error:","warning:")):
                    raise RuntimeError(out)
                outputs.append(out)
            return compare(CERTS[task],"".join(outputs))
        with tempfile.TemporaryDirectory(prefix="mabel_ii_") as folder:
            for f in list(ROOT.glob("*.py"))+[ROOT/"lp_witnesses.json",ROOT/"grid_proofs.drup.gz"]:
                shutil.copyfile(f,Path(folder)/f.name)
            out=command([sys.executable,"-B",task+".py"],folder)
            if task=="check_graphs":
                command([sys.executable,"-B","check_structure.py"],folder)
            return compare(task,out)
    except Exception as exc:
        return False,str(exc)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--lean",action="store_true",help="Also check both local Lean toolchains")
    p.add_argument("--jobs",type=int,default=2)
    args=p.parse_args()
    tasks=sorted(f.stem for f in ROOT.glob("check_*.py"))+["stress_cubic"]
    if args.lean:
        tasks+=list(CERTS)
    failures=0
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        runs={name:pool.submit(step,name) for name in tasks}
        for name,job in runs.items():
            success,delta=job.result()
            print(name,"PASS" if success else "FAIL",flush=True)
            if not success:
                failures+=1
                print(delta,flush=True)
    print("Replays",len(tasks),"failed",failures,flush=True)
    sys.exit(int(bool(failures)))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
