"""Replay a single rooted seed with an independent meet-in-the-middle path check."""
import ctypes as ct
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter
from balanced_root_census import Census,root,struct


def build():
    src=(root/'balanced_root_census.c').read_text()
    other=(struct/'2026-11-28_root_mitm.c').read_text()
    start=other.index('static bits prefixMask')
    end=other.index('static void vertices(',start)
    helper=other[start:end].replace('if (!steps) {','if (prefixCount >= 65536) return;\n    if (!steps) {',1)
    helper=helper.replace('if(!prefixCount)continue;', '''
        if(prefixCount==65536){
            endpoints(s,a,1ull<<a,0,q,&valid,lengths&(1ull<<q),rooted&(1ull<<q));
            continue;
        }
        if(!prefixCount)continue;''')
    src=src.replace('static int can_high(', helper+'\nstatic int can_high(')
    src=src.replace('int cap=63-__builtin_clzll(lengths|rooted);\n        endpoints(s,active,1ull<<active,0,cap,&valid,lengths,rooted);',
                    'valid=compatibleEndpoints(s,active,valid,lengths,rooted);')
    path=root/'balanced_root_alternate.c'
    path.write_text(src)
    tc=Path(subprocess.check_output(['elan','which','lean'],cwd=root.parent/'mathlib4',text=True).strip()).parent.parent
    subprocess.run([str(tc/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(tc/'lib'),'-L'+str(tc/'lib'),str(path),'-o',str(path.with_suffix('.dll'))],check=True)


if __name__=='__main__':
    if '--build' in sys.argv:build()
    n,excess,seed=map(int,sys.argv[1:4])
    prior=[d for d in (3,5,9,17,33) if d<seed]
    state=Census(n=n,seed=seed,excess=excess,budget=10**10,lengths=sum(1<<d for d in (4,8,16,32)),rootForbidden=sum(1<<d for d in prior))
    dll=ct.CDLL(str(root/'balanced_root_alternate.dll'))
    dll.census.argtypes=[ct.POINTER(Census)]
    start=perf_counter()
    dll.census(ct.byref(state))
    print(json.dumps(dict(n=n,excess=excess,seed=seed,nodes=state.visits,complete=state.complete,
                          exhausted=not state.stopped,seconds=round(perf_counter()-start,3),checker='half-paths')),flush=True)
