"""Compare every graph generated at small orders with independent nauty-geng classes."""
import ctypes as ct
from pathlib import Path
import subprocess
import sys
from balanced_root_census import Census, root
from two_defects import graph6, has_cycle

sys.path.insert(0, str(root.parent / 'structural' / 'deps'))
import igraph


def canonical(neighbors):
    n = len(neighbors)
    edges = [(j,i) for i,row in enumerate(neighbors) for j in range(i) if row & 1<<j]
    g = igraph.Graph(n, edges)
    return tuple(sorted(g.permute_vertices(g.canonical_permutation()).get_edgelist()))


def reference(n):
    prefix='/tmp/erdos64-reviewer/tool/usr/'
    cmd=['wsl.exe','-d','TheoremFactory-Checker','--','env','LD_LIBRARY_PATH='+prefix+'lib/x86_64-linux-gnu:'+prefix+'lib',
         prefix+'bin/nauty-geng','-qc','-d2',str(n)]
    out = {}
    for row in subprocess.check_output(cmd).splitlines():
        adj = graph6(row)
        d = [x.bit_count() for x in adj]
        if d.count(2) != 1:
            continue
        r = d.index(2)
        if any(d[u] > 3 and adj[r] >> u & 1 for u in range(n)):
            continue
        if any(d[u] > 3 and d[v] > 3 and adj[u] >> v & 1 for u in range(n) for v in range(u)):
            continue
        out[canonical(adj)] = sum(1<<k for k in (4,8) if has_cycle(adj,k))
    return out


def main():
    src = (root/'balanced_root_census.c').read_text()
    src = src.replace('static int idx(', 'static void (*emit)(int,bits*);\n__declspec(dllexport) void set_emit(void (*fn)(int,bits*)){emit=fn;}\nstatic int idx(')
    src = src.replace('++s->complete;', '++s->complete; if(emit) emit(known,s->adj);')
    helper = root/'balanced_root_control.c'
    helper.write_text(src)
    tc = Path(subprocess.check_output(['elan','which','lean'],cwd=root.parent/'mathlib4',text=True).strip()).parent.parent
    subprocess.run([str(tc/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(tc/'lib'),'-L'+str(tc/'lib'),str(helper),'-o',str(helper.with_suffix('.dll'))],check=True)
    dll = ct.CDLL(str(helper.with_suffix('.dll')))
    callback = ct.CFUNCTYPE(None,ct.c_int,ct.POINTER(ct.c_ulonglong))
    for n in map(int,sys.argv[1:] or range(5,9)):
        ref=reference(n)
        for mask in (0,1<<4,1<<8,(1<<4)|(1<<8)):
            desired={k for k,c in ref.items() if not(c & mask)}
            got=set()
            @callback
            def record(n, rows):
                got.add(canonical(rows[:n]))
            dll.set_emit(record)
            state = Census(n=n,seed=1,excess=100,budget=10**9,lengths=mask)
            dll.census(ct.byref(state))
            assert not state.stopped and got==desired,(n,mask,len(got),len(desired),got-desired,desired-got)
            print(n,mask,len(got),flush=True)


if __name__ == '__main__':
    main()
