"""Verify small moduli after the continuous argument for all six-orbit matchings."""
import ctypes
from pathlib import Path
import subprocess

here=Path(__file__).resolve().parent
src=here/'2026-11-29_six_rim_small.c'; dll=src.with_suffix('.dll')
tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.33.1','--print-prefix'],text=True).strip())
subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld',
                '-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(src),'-o',str(dll)],check=True)
audit=ctypes.CDLL(str(dll)).audit
slopes=[(5,2),(7,2),(7,3),(8,3),(9,2),(9,4),(10,3),(11,2),(11,3),(11,4),
 (11,5),(12,5),(13,2),(13,3),(13,4),(13,5),(13,6),(14,3),(14,5),(15,2),
 (15,4),(15,7),(17,2),(17,4),(17,5),(17,7),(17,8),(18,5),(18,7),(19,4),
 (19,5),(21,8),(23,3),(23,8),(26,3),(26,9)]
for m,k in sorted(slopes+[(m,1) for m in range(1,15)]):
    out=(ctypes.c_ulonglong*8)();audit(m,k,out)
    print(m,k,*out,flush=True)
    assert not out[7]
