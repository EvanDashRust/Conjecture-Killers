"""Regenerate all four streamed certificates in an isolated temporary path."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import shlex
import subprocess
import sys


HERE=Path(__file__).resolve().parent
A=HERE.parents[1]/"astra63"


def main():
    with TemporaryDirectory(prefix="vise_spare_") as d:
        binary=Path(d)/("spare.exe" if os.name=="nt" else "spare")
        compiler=shlex.split(os.environ["CC"]) if "CC" in os.environ else [sys.executable,"-m","ziglang","cc"]
        subprocess.run(compiler+["-std=c11","-O3",str(A/"check_radius_spare.c"),
                                "-o",str(binary)],check=True,cwd=d)
        def run(i):
            p=subprocess.run([sys.executable,"-B",str(A/"check_radius_spare.py"),
                              str(binary),str(i)],capture_output=True,text=True,check=True)
            return p.stderr.strip()+"\n"+p.stdout.strip()
        with ThreadPoolExecutor(max_workers=2) as pool:
            logs=list(pool.map(run,range(1,5)))
    expected=(A/"check_radius_spare.txt").read_text(encoding="utf-8-sig")
    for i,row in enumerate(logs,1):
        print(row)
        assert row.strip() in expected,(i,row)
    print("All four traces match the pinned verification record.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    main()
