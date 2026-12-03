"""Compare two-port enumeration against nauty-geng by full graph isomorphism sets."""
import ctypes as ct
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import sys

from two_root_seed import Census
from two_defects import graph6, has_cycle

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE.parent / 'structural' / 'deps'))
import igraph


def canonical(n, masks):
    edges = [(i, j) for i in range(n) for j in range(i) if masks[i] & (1<<j)]
    assert sorted(int(masks[i]).bit_count() for i in range(n)) == [2, 2] + [3] * (n - 2)
    graph = igraph.Graph(n, edges)
    assert graph.is_connected()
    return tuple(sorted(graph.permute_vertices(graph.canonical_permutation()).get_edgelist()))


def reference(n):
    tree = '/tmp/erdos64-reviewer/tool/usr/'
    cmd = ['wsl.exe','-d','TheoremFactory-Checker','--','env',
           'LD_LIBRARY_PATH='+tree+'lib/x86_64-linux-gnu:'+tree+'lib',tree+'bin/nauty-geng',
           '-qc','-d2','-D3',str(n), str((3*n-2)//2)]
    classes = {k:set() for k in ((),(4,),(8,),(4,8))}
    for line in subprocess.check_output(cmd).splitlines():
        g = graph6(line)
        key = canonical(n,g)
        forbidden = {k for k in (4,8) if has_cycle(g,k)}
        for chosen, bucket in classes.items():
            if forbidden.isdisjoint(chosen):
                bucket.add(key)
    return classes


def main(ns):
    src = (BASE / 'two_root_seed.c').read_text()
    src = src.replace('static int idx(', 'static void (*emit)(int,bits*);\n__declspec(dllexport) void set_emit(void (*fn)(int,bits*)){emit=fn;}\nstatic int idx(')
    src = src.replace('++s->complete;', '++s->complete; if(emit) emit(known,s->adj);')
    helper = BASE / 'two_root_control.c'
    helper.write_text(src)
    tool = Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
    subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(tool/'lib'),
                    '-L'+str(tool/'lib'), str(helper), '-o',str(helper.with_suffix('.dll'))],check=True)
    dll = ct.CDLL(str(helper.with_suffix('.dll')))
    Callback = ct.CFUNCTYPE(None, ct.c_int, ct.POINTER(ct.c_ulonglong))
    dll.set_emit.argtypes = [Callback]
    dll.census.argtypes = [ct.POINTER(Census)]
    for n in ns:
        for mask, expected in reference(n).items():
            actual = set()
            @Callback
            def record(n, masks):
                actual.add(canonical(n, masks))
            dll.set_emit(record)
            state = Census(n=n,seed=1,budget=10**12,lengths=sum(1<<k for k in mask))
            dll.census(state)
            assert not state.stopped and actual == expected, (n, mask, len(actual), len(expected))
            print(n, mask, len(actual), 'match', flush=True)


if __name__ == '__main__':
    main([int(n) for n in sys.argv[1:]])
