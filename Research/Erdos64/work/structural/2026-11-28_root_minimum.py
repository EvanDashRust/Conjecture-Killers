"""Reproduce the minimum rooted order avoiding cycles of four and eight.

The two mandatory root-cycle lengths follow by the rooted surgery in the
accompanying structural note.  BLISS canonicalization identifies isomorphic
outputs.  A separate full simple-cycle search checks every positive output.
"""
from collections import Counter
import importlib.util
from pathlib import Path

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('controls', base / '2026-11-28_root_controls.py')
controls = importlib.util.module_from_spec(spec)
spec.loader.exec_module(controls)

if __name__ == '__main__':
    controls.build_control_dll()
    for n in range(5, 24, 2):
        graphs = set()
        for anchor, prior in ((6, []), (10, [6])):
            if anchor <= n:
                graphs.update(controls.native_graphs(n, [4, 8], anchor, False, prior))
        print(n, len(graphs))
        assert len(graphs) == (4 if n == 23 else 0)
        spectrum_counts = []
        for _, edges in sorted(graphs):
            adjacency = [set() for _ in range(n)]
            for a, b in edges:
                adjacency[a].add(b)
                adjacency[b].add(a)
            assert sorted(map(len, adjacency)) == [2] + [3] * (n - 1)
            spectrum = Counter(map(len, controls.cycles(adjacency)))
            assert 4 not in spectrum and 8 not in spectrum
            print(edges, sorted(spectrum), spectrum[16])
            spectrum_counts.append(spectrum[16])
        if graphs:
            assert sorted(spectrum_counts) == [111, 157, 173, 193]
