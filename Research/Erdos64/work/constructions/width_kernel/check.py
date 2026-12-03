"""Compile the certificate with the Lean toolchain selected by Elan."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess

root=Path(__file__).resolve().parent
out=root/'build'
out.mkdir(exist_ok=True)
env=dict(os.environ,LEAN_PATH=str(out))


def check(source):
    command=[os.getenv('LEAN','lean'),'-j1','-o',str(out/source.with_suffix('.olean').name),source.name]
    subprocess.run(command,cwd=root,env=env,check=True)


if __name__=='__main__':
    check(root/'WidthPrelude.lean')
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check,sorted(root.glob('WidthRows*.lean'))))
    check(root/'WidthConclusion.lean')
    check(root/'WidthLayout.lean')
    check(root/'WidthAxioms.lean')
