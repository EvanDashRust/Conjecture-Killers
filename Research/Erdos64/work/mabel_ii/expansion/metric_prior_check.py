"""Replay the endpoint/strip computations used by the intermediate-price proof."""
import os
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]/"astra63"
NAMES=("gap_parity","four_jump_interval","finite_strips",
       "paired_strip_parity","strip_partition","corridor_conversion")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Use assertions")
    for name in NAMES:
        base="check_"+name
        done=subprocess.run([sys.executable,"-B",base+".py"],cwd=ROOT,
                            env=dict(os.environ,PYTHONUTF8="1"),check=True,
                            capture_output=True,encoding="utf-8")
        expected=(ROOT/(base+".txt")).read_text(encoding="utf-8-sig")
        assert not done.stderr.strip(),done.stderr
        assert done.stdout.strip()==expected.strip(),(base,done.stdout,expected)
        print(base,"PASS",flush=True)
