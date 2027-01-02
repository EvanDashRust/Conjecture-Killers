"""Regenerate or verify exact receipts using the scripts in this directory."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
update = sys.argv[1:] == ["--update"]
if sys.argv[1:] and not update:
    raise SystemExit("usage: python -B verify.py [--update]")
for script in sorted(HERE.glob("check_*.py")):
    result = subprocess.run([sys.executable, "-B", str(script)], cwd=HERE,
                            text=True, stdout=subprocess.PIPE, check=True)
    out = script.with_suffix(".txt")
    if update:
        out.write_text(result.stdout, encoding="utf-8", newline="\n")
    if out.read_text(encoding="utf-8") != result.stdout:
        raise SystemExit(f"receipt differs for {script.name}")
    print(script.name, "OK")
    print(result.stdout, end="")
