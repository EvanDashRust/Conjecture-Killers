"""Check selected source files with the pinned toolchain and replay the compiled winding module."""

from pathlib import Path
import os
import subprocess
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent.parent
mathlib=root/"work"/"mathlib4"
source=root/"work"/"shore_push"
def run(args, cwd, env=None):
    print("+"," ".join(map(str,args)),flush=True)
    subprocess.run(args,cwd=cwd,env=env,check=True)

if __name__=="__main__":
    revision=subprocess.check_output(["git","rev-parse","HEAD"],cwd=mathlib,text=True).strip()
    assert revision=="0df444a360eaa60ab8c11dca51a86af692955474"
    lean=subprocess.check_output(["elan","which","lean"],cwd=mathlib,text=True).strip()
    checker=subprocess.check_output(["elan","which","leanchecker"],cwd=mathlib,text=True).strip()
    run([lean,"--version"],mathlib)
    print("mathlib",revision,flush=True)
    with TemporaryDirectory() as d:
        libraries=[Path(d),mathlib/".lake/build/lib/lean",
                   *sorted(mathlib.glob(".lake/packages/*/.lake/build/lib/lean"))]
        env={**os.environ,"LEAN_PATH":os.pathsep.join(map(str,libraries))}
        for name in ["PolygonBlockWinding","HexagonTurnSchedule","OrdinaryHall",
                     "PeripheralMateStep","SingletonPort","HexThetaImage","FourDistanceForest"]:
            run([lean,"-o",str(Path(d)/(name+".olean")),name+".lean"],source,env)
            if name=="PolygonBlockWinding":
                run([checker,"--verbose",name],Path(d),env)
    print("All listed commands exited 0.",flush=True)
