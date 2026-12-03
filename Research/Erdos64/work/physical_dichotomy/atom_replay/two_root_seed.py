"""Connected simple two-port graphs, rooted at port zero, from scratch or a fixed cycle."""
import argparse
import ctypes as ct
import json
import subprocess
from pathlib import Path
from time import perf_counter

HERE = Path(__file__).parent
LIBRARY = HERE / 'two_root_path.dll'


class Census(ct.Structure):
    _fields_ = [(key, ct.c_ulonglong) for key in ('visits', 'complete', 'budget', 'lengths', 'rootForbidden')]
    _fields_ += [('adj', ct.c_ulonglong * 64), ('degree', ct.c_int * 64)]
    _fields_ += [(key, ct.c_int) for key in ('n', 'seed', 'triangle', 'stopped', 'secondRoot')]
    _fields_ += [('witness', ct.c_int * 128)]


def build():
    tool = Path(subprocess.check_output(['lean', '--print-prefix'], text=True).strip())
    subprocess.run([str(tool / 'bin' / 'clang.exe'), '-O3', '-shared', '-fuse-ld=lld',
                    '-B'+str(tool/'lib'), '-L'+str(tool/'lib'), str(HERE/'two_root_seed.c'),
                    '-o', str(LIBRARY)], check=True)


def check(n, cap, seed, mask, path):
    state = Census(n=n, seed=seed, budget=cap, triangle=2 if path else 0, lengths=sum(1<<d for d in mask))
    dll = ct.CDLL(str(LIBRARY))
    dll.census.argtypes = [ct.POINTER(Census)]
    start = perf_counter()
    dll.census(state)
    print(json.dumps({'n': n, 'seed': seed, 'mask': mask, 'visits': state.visits,
                      'complete':state.complete,'exhausted':not state.stopped,
                      'seconds':round(perf_counter()-start,3),
                      'witness': [divmod(x,64) for x in state.witness if x] if state.complete else None}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('orders', nargs='+', type=int)
    parser.add_argument('--budget', type=int, default=10**12)
    parser.add_argument('--seed', type=int, default=1)
    parser.add_argument('--paths', action='store_true')
    parser.add_argument('--mask', type=int, nargs='*', default=[4,8,16])
    args = parser.parse_args()
    if not LIBRARY.exists():
        build()
    for order in args.orders:
        for seed in ([s for s in (4,8,16,32) if s<=order] if args.paths else [args.seed]):
            check(order, args.budget, seed, args.mask, args.paths)
