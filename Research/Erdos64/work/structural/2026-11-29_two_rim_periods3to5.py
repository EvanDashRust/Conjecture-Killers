"""Short finite remainders of periods three, four and five."""
from pathlib import Path
import ctypes,subprocess,runpy
here=Path(__file__).resolve().parent
ar=runpy.run_path(str(here/'2026-11-29_periodic_arithmetic.py'))
src=here/'2026-11-29_six_rim_small.c'; dll=src.with_suffix('.dll')
tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.33.1','--print-prefix'],text=True).strip())
subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld',
                '-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(src),'-o',str(dll)],check=True)
audit=ctypes.CDLL(str(dll)).audit_period
for g,unit_limit in [(3,1),(4,6),(5,3)]:
    opts=ar['possible'](g)
    residues=[(m,k) for m,k in opts if not ar['forces'](g,m,k)]
    totals=0
    for m,k in residues+[(m,1) for m in range(1,unit_limit+1)]:
        out=(ctypes.c_ulonglong*8)();audit(g,m,k,out)
        assert out[7]==0,(g,m,k)
        totals+=out[g]
    print(g,'arithmetic candidates',len(opts),'remaining nontrivial slopes',residues,
          'two-spoke-free placements',totals,flush=True)
