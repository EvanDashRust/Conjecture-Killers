"""Enumerate connected three-port cubic fragments avoiding 4- and 8-cycles."""
import ctypes as ct
from pathlib import Path
import subprocess
import sys

from balanced40 import pack
from two_root_seed import Census
from two_root_controls import canonical

BASE = Path(__file__).parent
LIB = BASE/'three_poles.dll'


def build():
    src=(BASE/'two_root_seed.c').read_text()
    src=src.replace('known==s->n && s->secondRoot','known==s->n && s->secondRoot==2')
    src=src.replace('active && !s->secondRoot','active && s->secondRoot<2')
    src=src.replace('s->secondRoot=active;', '++s->secondRoot;').replace('s->secondRoot=0;', '--s->secondRoot;')
    src=src.replace('static int idx(', 'static void (*emit)(int,bits*);\n__declspec(dllexport) void set_emit(void (*fn)(int,bits*)){emit=fn;}\nstatic int idx(')
    src=src.replace('++s->complete;', '++s->complete; if(emit) emit(known,s->adj);')
    helper=BASE/'three_poles.c'
    helper.write_text(src)
    tool=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
    subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(tool/'lib'),
                    '-L'+str(tool/'lib'),str(helper),'-o',str(LIB)],check=True)


def run(n, full=False):
    import igraph
    dll=ct.CDLL(str(LIB))
    Callback=ct.CFUNCTYPE(None,ct.c_int,ct.POINTER(ct.c_ulonglong))
    dll.set_emit.argtypes=[Callback]
    dll.census.argtypes=[ct.POINTER(Census)]
    found=set()
    @Callback
    def record(order,masks):
        edges=[(i,j) for i in range(n) for j in range(i) if masks[i]>>j&1]
        graph=igraph.Graph(n,edges)
        assert sorted(graph.degree())==[2]*3+[3]*(n-3)
        canon=graph.permute_vertices(graph.canonical_permutation())
        g=[0]*n
        for a,b in canon.get_edgelist():
            g[a]|=1<<b;g[b]|=1<<a
        found.add(pack(g))
    dll.set_emit(record)
    forbidden=((1<<4)|(1<<8)|(1<<16)|(1<<32)) if full else ((1<<4)|(1<<8))
    state=Census(n=n,seed=1,budget=10**12,lengths=forbidden)
    dll.census(state)
    assert not state.stopped
    family='dyadic_free_three_poles' if full else 'three_poles'
    (BASE/f'{family}_{n}.g6').write_text(''.join(s+'\n' for s in sorted(found)))
    print(n,state.visits,state.complete,len(found),flush=True)


if __name__=='__main__':
    if not LIB.exists():build()
    full='--dyadic-free' in sys.argv
    for n in map(int,(x for x in sys.argv[1:] if x!='--dyadic-free')):run(n,full)
