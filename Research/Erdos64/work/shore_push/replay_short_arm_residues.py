"""Rebuild the residue theorems with the pinned compiler and replay their object."""
import os
from pathlib import Path
import subprocess
import tempfile


source = Path(__file__).resolve().with_name("ShortArmResidues.lean")
toolchain = "leanprover/lean4:v4.33.1"
root = Path(subprocess.check_output(["lean", "+" + toolchain, "--print-prefix"], text=True).strip())
suffix = ".exe" if os.name == "nt" else ""
lean = root / "bin" / ("lean" + suffix)
checker = root / "bin" / ("leanchecker" + suffix)


def run(args, log, **kwargs):
    completed = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **kwargs)
    print(completed.stdout, end="", file=log, flush=True)
    print(completed.stdout, end="", flush=True)
    completed.check_returncode()
    return completed.stdout


with tempfile.TemporaryDirectory() as directory, source.with_suffix(".verification.log").open("w", encoding="utf-8") as log:
    run([lean, "--version"], log)
    out = run([lean, "-o", str(Path(directory) / (source.stem + ".olean")), source.name], log, cwd=source.parent)
    audits = [line for line in out.splitlines() if "depends on axioms" in line]
    assert len(audits) == 8 and all(line.endswith("[propext, Quot.sound]") for line in audits), audits
    run([checker, "-v", source.stem], log, cwd=directory, env={**os.environ, "LEAN_PATH": directory})
    print("Source elaboration and separate kernel replay passed.", file=log)
