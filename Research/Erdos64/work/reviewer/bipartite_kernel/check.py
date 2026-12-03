"""Build the bipartite descent with the shared, pinned local Mathlib installation."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import shutil
import subprocess
import sys


root = Path(__file__).resolve().parent
work = root.parent.parent
parity = work / 'parity'
mathlib = work / 'mathlib4'
build = root / 'build'
build.mkdir(exist_ok=True)
common = (parity / 'Combined.lean').read_text(encoding='utf-8')
for lemma in ['square_of_repeated_pair', 'degree_induce', 'routed_dyadic', 'dyadic_of_double', 'dyadic_of_induce', 'one_side_count']:
    common = common.replace('private theorem ' + lemma + ' ', 'theorem ' + lemma + ' ')
(build / 'SharedParity.lean').write_text(common, encoding='utf-8')
shutil.copyfile(parity / 'PolynomialRouting.lean', build / 'PolynomialRouting.lean')
query = subprocess.check_output(['lake', 'env', sys.executable, '-c', 'import os;print(os.environ["LEAN_PATH"])'], cwd=mathlib, text=True)
paths = [str((mathlib / x).resolve()) for x in query.strip().split(os.pathsep)]
environ = dict(os.environ, LEAN_PATH=os.pathsep.join([str(build), *paths]))
lean = subprocess.check_output(['elan', 'which', 'lean'], cwd=mathlib, text=True).strip()


def compile_module(name):
    source = build / f'{name}.lean'
    if (root / source.name).exists():
        shutil.copyfile(root / source.name, source)
    command = [lean, '-j1', '-o', f'{name}.olean', source.name]
    completed = subprocess.run(command, cwd=build, env=environ, capture_output=True, encoding='utf-8')
    report = completed.stdout + completed.stderr
    (build / f'{name}.log').write_text(report, encoding='utf-8')
    print(report, flush=True)
    completed.check_returncode()
    print('checked', name, flush=True)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    targets = sys.argv[1:] or ['base', 'RoutedPairs', 'GeneralDescent', 'GraphWrapper', 'Reduction', 'bundle']
    for target in targets:
        if target == 'base':
            with ThreadPoolExecutor(max_workers=2) as pool:
                list(pool.map(compile_module, ['SharedParity', 'PolynomialRouting']))
        elif target == 'bundle':
            modules = [build / 'PolynomialRouting.lean', build / 'SharedParity.lean', *(root / f'{n}.lean' for n in ['RoutedPairs', 'GeneralDescent', 'GraphWrapper', 'Reduction'])]
            imports, bodies = [], []
            for source in modules:
                lines = source.read_text(encoding='utf-8').splitlines()
                imports.extend(line for line in lines if line.startswith('import Mathlib.'))
                bodies.append('\n'.join(line for line in lines if not line.startswith('import ')))
            (root / 'BipartiteDescent.lean').write_text('\n'.join(dict.fromkeys(imports)) + '\n' + '\n'.join(bodies) + '\n', encoding='utf-8')
            compile_module('BipartiteDescent')
        else:
            compile_module(target)
