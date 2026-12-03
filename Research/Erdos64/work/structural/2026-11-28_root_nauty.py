"""Cross-check small near-cubic graph sets against nauty's independent geng.

Run on Windows with the indicated WSL nauty tree. Environment variables
ERDOS_NAUTY_BIN and ERDOS_NAUTY_LIB can instead name a native geng binary
and its runtime libraries on Unix.
"""
import argparse
import importlib.util
import os
from pathlib import Path
import subprocess

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('controls', base / '2026-11-28_root_controls.py')
controls = importlib.util.module_from_spec(spec)
spec.loader.exec_module(controls)


def graph6(raw):
    n = raw[0] - 63
    bits = [((c - 63) >> j) & 1 for c in raw[1:] for j in range(5, -1, -1)]
    adjacency = [set() for _ in range(n)]
    k = 0
    for v in range(n):
        for u in range(v):
            if bits[k]:
                adjacency[v].add(u)
                adjacency[u].add(v)
            k += 1
    return adjacency


def nauty(n):
    if os.name == 'nt':
        tree = '/tmp/erdos64-reviewer/tool/usr'
        cli = ['wsl.exe', '-d', 'TheoremFactory-Checker', '--', 'env',
               'LD_LIBRARY_PATH=' + tree + '/lib/x86_64-linux-gnu:' + tree + '/lib',
               tree + '/bin/nauty-geng']
    else:
        cli = [os.environ.get('ERDOS_NAUTY_BIN', 'nauty-geng')]
    m = (3*n - 1)//2
    proc = subprocess.Popen(cli + ['-q', '-cf', '-d2', '-D3', str(n), f'{m}:{m}'],
                            stdout=subprocess.PIPE)
    result = set()
    for raw in proc.stdout:
        adj = graph6(raw.strip())
        colors = [int(len(a) == 2) for a in adj]
        assert colors.count(1) == 1
        edges = [(u, v) for u in range(n) for v in adj[u] if u < v]
        result.add(controls.canonical(n, edges, colors))
    assert proc.wait() == 0
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('orders', nargs='+', type=int)
    args = parser.parse_args()
    for n in args.orders:
        graphs = nauty(n)
        independent = controls.native_graphs(n, [4], 1, False, [])
        assert graphs == independent, (n, len(graphs), len(independent))
        print(n, len(graphs), 'rooted isomorphism sets match', flush=True)
