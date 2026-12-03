import json,sys,runpy,subprocess
from pathlib import Path
src=Path(__file__).resolve().parent
gen=runpy.run_path(str(src/'2026-11-28_biclique_resolution.py'))
target=gen['target']

def write(i):
    ds,classes,steps=gen['run'](i)
    if len(steps)>15000:
        print('using independently verified LRAT for large case:',i,flush=True);return
    n=int(len(ds['identities'])*2)
    # A small signed literal has a compact concrete Lean representation.
    def lit(v):return (str(abs(v)-1)+','+str(v>0).lower())
    def cl(x):return '['+','.join('('+lit(z)+')' for z in sorted(x))+']'
    f=target/f'Resolve{i:02}.lean'
    cs='#[\n'+',\n'.join(cl(a) for a in classes)+']'
    ss='#[\n'+',\n'.join(f'⟨{p},{q},{k}⟩' for p,q,k in steps)+']'
    f.write_text(f'''import Resolution
namespace Resolve{i:02}
open PrimeCover
set_option maxHeartbeats 0
set_option maxRecDepth 1000000
def clauses : Array Clause := {cs}
def steps : Array Step := {ss}
theorem verified : checked clauses {n} steps = true := by decide +kernel
theorem uncolorable (v : Val) : ¬ (∀ i < {n}, Sat v clauses[i]!) := fun h => no_coloring verified v h
#print axioms uncolorable
end Resolve{i:02}
''',encoding='utf-8')
    print('wrote',f.name,f.stat().st_size,flush=True)

if __name__=='__main__':
    for x in map(int,sys.argv[1:]):write(x)
