"""Rebuild an independent verifier for the supplied cubic graph6 catalogs."""
from pathlib import Path
import ctypes as ct
import json
import os
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent

def main():
    prev=json.loads((HERE/'one_two.json').read_text())
    with tempfile.TemporaryDirectory() as tmp:
        lib=Path(tmp)/('census.dll' if os.name=='nt' else 'census.so')
        if os.name=='nt':
            lean=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
            cmd=[str(lean/'bin/clang.exe'),'-shared','-fuse-ld=lld','-B'+str(lean/'lib'),'-L'+str(lean/'lib')]
        else:cmd=[os.environ.get('CC','cc'),'-fPIC','-shared']
        subprocess.run([*cmd,'-O3',str(HERE/'check_profiles.c'),'-o',str(lib)],check=True)
        dll=ct.CDLL(str(lib));out={}
        for n in range(4,17,2):
            total=ok=0;wits=[]
            for line in (HERE.parent/'reviewer'/f'cub{n:02d}.g6').read_text().splitlines():
                assert ord(line[0])-63==n
                stream=''.join(format(ord(c)-63,'06b') for c in line[1:])
                E=[a for j in range(n) for i in range(j) if stream[j*(j-1)//2+i]=='1' for a in (i,j)]
                assert len(E)==3*n
                legal=ct.c_int();w=ct.c_int()
                raw=dll.count_raw(n,(ct.c_int*len(E))(*E),ct.byref(legal),ct.byref(w))
                total+=raw;ok+=legal.value
                if raw:wits.append([line,w.value])
            assert total==prev[str(n)]['counts'].get('raw',0) and ok==0
            out[n]=[total,ok,wits]
            print(n,total,ok,wits,flush=True)
        (HERE/'independent_profiles.json').write_text(json.dumps(out,indent=1)+'\n')
        if os.name=='nt':
            import _ctypes
            _ctypes.FreeLibrary(dll._handle)
if __name__=='__main__':main()
