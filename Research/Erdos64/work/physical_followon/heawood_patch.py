"""Test private weight-1/2/3 subdivisions of the Fano incidence patch."""
from pathlib import Path
import ctypes as ct
import itertools
import json
import os
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import cycles_paths

def check(dll,omit,remove=()):
    vertices=[v for v in range(14) if v not in omit]
    E=[(vertices.index(i),vertices.index(7+j)) for i in range(7) for j in range(7)
       if (i-j)%7 in (0,1,3) and i in vertices and j+7 in vertices and (i,7+j) not in remove]
    n=len(vertices);cs=sorted(set(cycles_paths(n,E)),key=int.bit_count)
    near=[set(t) for t in E]
    ps=[(1<<i)|(1<<j)|(1<<k) for i,j,k in itertools.permutations(range(len(E)),3)
        if i<k and near[i]&near[j] and near[j]&near[k] and not(near[i]&near[k])]
    U=ct.c_uint
    limit=10000
    counts=(ct.c_ulonglong*3)(); keep=(U*(2*limit))()
    flat=sum((list(e) for e in E),[])
    dll.search(n,len(E),(ct.c_int*len(flat))(*flat),len(cs),(U*len(cs))(*cs),
               len(ps),(U*len(ps))(*ps),not omit and not remove,limit,counts,keep)
    assert counts[2] <= limit
    result=dict(vertices=vertices,edges=E,circuits=len(cs),three_edge_paths=len(ps),counts=list(counts),
                sample=[list(keep[2*i:2*i+2]) for i in range(counts[2])])
    print(omit,remove,list(counts),flush=True)
    return result

def main():
    with tempfile.TemporaryDirectory() as tmp:
        lib=Path(tmp)/('patch.dll' if os.name=='nt' else 'patch.so')
        if os.name=='nt':
            lean=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
            cmd=[str(lean/'bin/clang.exe'),'-shared','-fuse-ld=lld','-B'+str(lean/'lib'),'-L'+str(lean/'lib')]
        else:cmd=[os.environ.get('CC','cc'),'-fPIC','-shared']
        subprocess.run([*cmd,'-O3',str(HERE/'heawood_patch.c'),'-o',str(lib)],check=True)
        dll=ct.CDLL(str(lib))
        res={str(o):check(dll,o) for o in ([],[0],[0,7],[0,1])}
        (HERE/'heawood_patch.json').write_text(json.dumps(res,indent=1)+'\n')
        if os.name=='nt':
            import _ctypes
            _ctypes.FreeLibrary(dll._handle)
if __name__=='__main__':main()
