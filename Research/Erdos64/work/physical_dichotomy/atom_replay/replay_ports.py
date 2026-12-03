"""Recompile and count connected two-port atoms or the smaller one-port case.
Use the pinned Mathlib directory as current directory on Windows for Lean clang.
"""
import argparse
import ctypes as ct
import json
import os
from pathlib import Path
import subprocess
import tempfile
HERE=Path(__file__).resolve().parent


def run(ports):
    source=HERE/('one_root.c' if ports==1 else 'two_root_seed.c')
    with tempfile.TemporaryDirectory() as dst:
        if os.name=='nt':
            lib=Path(dst)/'check.dll'
            lean=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
            cmd=[str(lean/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(lean/'lib'),'-L'+str(lean/'lib')]
        else:
            lib=Path(dst)/'check.so'
            cmd=[os.environ.get('CC','cc'),'-O3','-fPIC','-shared','-D__declspec(x)=']
        subprocess.run([*cmd,str(source),'-o',str(lib)],check=True)
        fields=[(v,ct.c_ulonglong) for v in ('visits','complete','budget','lengths','rootForbidden')]
        fields += [('adj',ct.c_ulonglong*64),('degree',ct.c_int*64)]
        fields += [(v,ct.c_int) for v in ('n','seed','triangle','stopped')]
        if ports==2:fields.append(('secondRoot',ct.c_int))
        class State(ct.Structure):
            _fields_=fields+[('witness',ct.c_int*128)]
        dll=ct.CDLL(str(lib))
        dll.census.argtypes=[ct.POINTER(State)]
        for n in (range(3,15,2) if ports==1 else range(4,29,2)):
            s=State(n=n,seed=1,budget=10**9,lengths=sum(1<<k for k in (4,8,16)))
            dll.census(ct.byref(s))
            print(json.dumps(dict(n=n,ports=ports,visited=s.visits,terminal_graphs=s.complete,exhausted=not s.stopped)),flush=True)
            assert not s.stopped and not s.complete
        if os.name=='nt':
            import _ctypes
            _ctypes.FreeLibrary(dll._handle)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('ports',type=int,choices=(1,2))
    run(p.parse_args().ports)
