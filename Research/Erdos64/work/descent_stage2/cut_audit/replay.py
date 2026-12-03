"""Check one of the audit sources against the existing pinned local build."""
from pathlib import Path
import argparse
import os
import subprocess
import sys

root = Path(__file__).resolve().parent
work = root.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--mathlib',type=Path,default=work/'mathlib4')
parser.add_argument('--all',action='store_true',help='build the four supplied dependency sources first')
parser.add_argument('modules',nargs='*')
args = parser.parse_args()
mathlib = args.mathlib.resolve()
shared = work / 'reviewer/bipartite_kernel/build'
lake = os.environ.get('LAKE','lake')
lookup = subprocess.check_output([lake,'env',sys.executable,'-c',
                                  'import os;print(os.environ["LEAN_PATH"])'],
                                 cwd=mathlib,text=True)
search = [str((mathlib/p).resolve()) for p in lookup.strip().split(os.pathsep)]
env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(root),str(shared),*search]))
lean = os.environ.get('LEAN') or subprocess.check_output(['elan','which','lean'],cwd=mathlib,text=True).strip()
modules = [] if not args.all else ['SharedParity','PolynomialRouting','RoutedPairs','GeneralDescent']
modules += args.modules or ['CutAudit', 'MixedRows', 'PhysicalCut']
for name in modules:
    result = subprocess.run([lean,'-j1','-o',f'{name}.olean',f'{name}.lean'],cwd=root,env=env,
                            capture_output=True,text=True,encoding='utf-8')
    log = result.stdout + result.stderr
    (root/f'{name}.log').write_text(log,encoding='utf-8')
    sys.stdout.reconfigure(encoding='utf-8')
    print(log,flush=True)
    result.check_returncode()
