"""Build all class-two theta sources against the pinned Mathlib checkout."""
from pathlib import Path
import subprocess,sys
here=Path(__file__).resolve().parent
names=['VoltageBarbell','ClassTwoSeparation','ClassTwoTheta','ClassTwoLattice']
for module, batches in [('A7',1),('H15',6)]:
    start='ClassTwo'+module
    names+=[start+'Data']+[start+'Checks'+str(i) for i in range(batches)]
    names += [start+'Cycles',start+'Lattice']
subprocess.run([sys.executable,str(here/'check_h7_ring_lean.py'),sys.argv[1],*names],check=True)
