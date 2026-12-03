"""Generate lean declarations over literal bit masks, with separately compiled proof chunks."""
from pathlib import Path
import runpy,sys,subprocess,os
from time import monotonic

here=Path(__file__).resolve().parent
db=runpy.run_path(str(here/'2026-11-29_biclique_kernel.py'))
dst=db['dst']

def bits(lits):
    return sum(1<<(2*(abs(k)-1)+(k>0)) for k in lits)

def tree(items):
    if len(items)==1:return str(items[0][1])
    n=len(items)//2
    return f'(if i < {items[n][0]} then {tree(items[:n])} else {tree(items[n:])})'

def emit(case,run=False):
    _,vals,pred,orig,adds=db['data_for'](case)
    base='Packed'+f'{case:02}'
    idx={c:k for k,c in enumerate(orig)}
    num={k:bits(val) for k,val in vals.items() if k in idx or k in pred}
    def write(mod,lines):
        (dst/(mod+'.lean')).write_text('\n'.join(lines)+'\n',encoding='utf8')
    start=['namespace PackedPrimeCover',f'namespace Case{case:02}','set_option maxRecDepth 8192']
    end=[f'end Case{case:02}','end PackedPrimeCover']
    roots=base+'Roots'
    lines=['import PackedUnit']+start;branches=[]
    for k in range(0,len(orig),48):
        cut=orig[k:k+48]; name='r'+str(k); branches.append((k, name+' i'))
        lines.append(f'def {name} (i : Nat) : Nat := {tree([(idx[c],num[c]) for c in cut])}')
    lines.append(f'def root (i : Nat) : Nat := {tree(branches)}')
    write(roots,lines+end)
    sources=[roots]; step=180
    for offset in range(0,len(adds),step):
        group=adds[offset:offset+step]
        lines=[f'import {sources[-1]}']+start+['variable (v : Val) (h : ∀ i, Holds v (root i))','include h']
        for k in group:
            assumed=set(vals[k]);hints=[];hyps=[]
            for parent in pred[k]:
                rem=set(vals[parent])-assumed
                pr=f'(h {idx[parent]})' if parent in idx else f'(t{parent} v h)'
                if not rem:
                    target=num[parent]
                    tail=f'(endParents {pr})'
                    break
                assert len(rem)==1
                lit=next(iter(rem));assumed.add(-lit)
                hints.append(f'⟨{num[parent]},{abs(lit)-1},{str(lit>0).lower()}⟩');hyps.append(pr)
            else:raise RuntimeError('no RUP contradiction')
            ev=''.join(f'(addParent {p} ' for p in hyps)+tail+')'*len(hyps)
            lines.append(f'theorem t{k} : Holds v {num[k]} := rup (a:={num[k]}) (target:={target}) (hs:=[{",".join(hints)}]) (by decide +kernel) {ev}')
        if group[-1]==adds[-1]:
            lines+= [f'theorem no_assignment : False := by simpa [Holds] using t{group[-1]} v h','#print axioms no_assignment']
        name=base+f'S{offset//step:03}';sources.append(name);write(name,lines+end)
    if run:
        env=dict(os.environ,LEAN_PATH=str(dst))
        for name in sources:
            t0=monotonic()
            with (dst/(name+'.log')).open('w',encoding='utf8') as log:
                result=subprocess.run(['lean','+leanprover/lean4:v4.33.1','-j1','-M3000','-o',str(dst/(name+'.olean')),str(dst/(name+'.lean'))],
                                      env=env,stdout=log,stderr=subprocess.STDOUT)
            print(case,name,result.returncode,round(monotonic()-t0,2),flush=True)
            if result.returncode:raise SystemExit(result.returncode)

if __name__=='__main__':
    for k in sys.argv[1:]:
        if k.isnumeric():emit(int(k),'--run' in sys.argv)
