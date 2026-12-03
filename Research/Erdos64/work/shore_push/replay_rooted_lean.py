"""Replay the three rooted-spectrum files using the existing pinned mathlib build."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile


here = Path(__file__).resolve().parent
work = here.parent
mathlib = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else work / "mathlib4"
revision = subprocess.check_output(
    ["git", "-C", str(mathlib), "rev-parse", "HEAD"], text=True
).strip()
assert revision == "0df444a360eaa60ab8c11dca51a86af692955474", revision
lean = subprocess.check_output(["elan", "which", "lean"], cwd=mathlib, text=True).strip()
print(f"mathlib {revision}", flush=True)
subprocess.run([lean, "--version"], check=True)
sources = [
    work / "parity" / "DoubleCycle.lean",
    here / "RootedSynchronization.lean",
    here / "RootedMidpoint.lean",
    here / "RootedTwoJoin.lean",
]
with tempfile.TemporaryDirectory() as temp:
    libraries = [
        Path(temp),
        mathlib / ".lake/build/lib/lean",
        *sorted(mathlib.glob(".lake/packages/*/.lake/build/lib/lean")),
    ]
    env = {**os.environ, "LEAN_PATH": os.pathsep.join(map(str, libraries))}
    for source in sources:
        print(f"Checking {source.name}", flush=True)
        subprocess.run(
            [lean, "-o", str(Path(temp) / f"{source.stem}.olean"), source.name],
            cwd=source.parent,
            env=env,
            check=True,
        )
