"""Run deterministic local experiments. This program does not imply uniform bounds."""
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys

root = Path(__file__).resolve().parent


def run(*args):
    return check_output([sys.executable, "-B", *args], cwd=root, text=True)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("usage: python -B verify.py [--record]")
    with TemporaryDirectory() as td:
        prefix = str(Path(td) / "two")
        # Rebind the saved proof to the checked instance and family.
        out = run("fold.py", "two_tips.json", "--family", "7", "--save", prefix)
        assert (Path(prefix+".cnf").read_text() == (root/"two_tips.cnf").read_text())
        assert (Path(prefix+".map.json").read_text() == (root/"two_tips.map.json").read_text())
        print(out, end="")
        print(run("rup.py", "two_tips"), end="")
    for script in sorted(root.glob("check_*.py")):
        output = run(str(script))
        receipt = script.with_suffix(".txt")
        if sys.argv[1:]:
            receipt.write_text(output, encoding="utf-8", newline="\n")
        assert receipt.read_text(encoding="utf-8") == output, script
        print(script.name, "OK", flush=True)
