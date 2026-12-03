"""Expand only the reachable LRAT subproof into individually kernel-checked propagations."""
from pathlib import Path
from itertools import permutations,product
from collections import Counter
import json,sys,runpy

here=Path(__file__).resolve().parent
check_initial=runpy.run_path(str(here/'2026-11-28_biclique_resolution.py'))['initial']
target=here/'biclique_final'
dst=here/'biclique_colors'

def check_orbits():
    reps={tuple(json.loads((target/f'{i:02}.json').read_text())['sig']) for i in range(19)}
    images=Counter()
    for rep in reps:
        orb=set()
        for p in permutations(range(3)):
            for k in range(8):
                cols=[sum((((s>>p[j])&1)^((k>>j)&1))<<j for j in range(3)) for s in rep]
                orb.update(permutations(cols))
        images.update(orb)
    assert set(images)==set(product(range(8),repeat=4)) and all(x==1 for x in images.values())
    print('Exact partition of all 4096 input parities into 19 certified orbits.',flush=True)

def data_for(i):
    data=json.loads((target/f'{i:02}.json').read_text())
    base=check_initial(data); n=len(base)
    vals={k+1:sorted(c) for k,c in enumerate(base)};pred={};last=None
    for line in (target/f'{i:02}.lrat').read_text().splitlines():
        w=line.split()
        if 'd' in w:continue
        z=list(map(int,w));mid=z.index(0);j=z[0];claim=z[1:mid];hints=z[mid+1:-1]
        vals[j]=claim;assert all(k in vals and k<j for k in hints)
        pred[j]=hints
        if not claim:last=j;break
    assert last is not None
    needed={last}
    for j in reversed(pred):
        if j in needed:needed.update(pred[j])
    orig=sorted(k for k in needed if k<=n)
    adds=sorted(k for k in needed if k>n)
    return data,vals,pred,orig,adds

def clausestr(cl):
    return '['+','.join(f'({abs(k)-1},{str(k>0).lower()})' for k in cl)+']'

def mk_tree(orig):
    if len(orig)==1:return f'c{orig[0]}'
    k=len(orig)//2
    return f'(if i < {orig[k]} then {mk_tree(orig[:k])} else {mk_tree(orig[k:])})'

def save(i):
    data,vals,pred,orig,adds=data_for(i)
    lines=['import UnitProof','','namespace PrimeCover',f'namespace Case{i:02}','set_option maxRecDepth 8192','']
    for k in orig+adds:
        lines.append(f'def c{k} : Clause := {clausestr(vals[k])}')
    lines+=['',f'def root (i : Nat) : Clause := {mk_tree(orig)}','','variable (v : Val) (h : ∀ i, Sat v (root i))','include h','']
    for k in orig:lines.append(f'theorem t{k} : Sat v c{k} := h {k}')
    for k in adds:
        parents=pred[k];names=','.join(f'c{p}' for p in parents)
        evidence=''.join(f'(parents_cons (t{p} v h) ' for p in parents)+'(parents_nil v)'+')'*len(parents)
        lines.append(f'theorem t{k} : Sat v c{k} := rupSound (a:=c{k}) (hs:=[{names}]) (by decide +kernel) {evidence}')
    lines += [f'theorem no_assignment : False := by simpa [Sat,c{adds[-1]}] using t{adds[-1]} v h',
              '#print axioms no_assignment',f'end Case{i:02}','end PrimeCover']
    (dst/f'RupCase{i:02}.lean').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print(i,len(orig),len(adds),sum(len(pred[k]) for k in adds),flush=True)

if __name__=='__main__':
    check_orbits()
    for k in map(int,sys.argv[1:]):save(k)
