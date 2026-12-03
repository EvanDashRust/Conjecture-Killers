"""Small independent raw proof replay. Does not expand RUP into a large DAG."""
from pathlib import Path
import sys,subprocess,runpy,json
parent=Path(__file__).resolve().parent
c=runpy.run_path(str(parent/'2026-11-28_biclique_resolution.py'))

def check(i,where):
    target=parent/where
    data=json.loads((target/f'{i:02}.json').read_text())
    base=c['initial'](data); n=len(data['cycles']);cfile=target/f'{i:02}.cnf'
    lfile=target/f'{i:02}.lrat'
    cfile.write_text(f'p cnf {n} {len(base)}\n'+''.join(' '.join(map(str,sorted(a)))+' 0\n' for a in base))
    pref=subprocess.check_output(['lean','+leanprover/lean4:v4.33.1','--print-prefix'],text=True).strip()
    p=subprocess.run([str(Path(pref)/'bin'/'cadical.exe'),'--lrat','--no-binary','-q',str(cfile),str(lfile)],
                     capture_output=True,text=True)
    assert p.returncode==20,p.stdout+p.stderr
    clauses={i+1:s for i,s in enumerate(base)}
    additions=0;hints=0;empty=False
    with lfile.open() as f:
        for line in f:
            w=line.split()
            if 'd' in w:
                for t in w[w.index('d')+1:-1]:clauses.pop(int(t),None)
                continue
            nums=list(map(int,w));idx=nums[0];mid=nums.index(0);claim=frozenset(nums[1:mid])
            assumptions=set(claim);conflict=False
            for k in nums[mid+1:-1]:
                assert k>0
                remaining=clauses[k]-assumptions
                if not remaining:conflict=True;break
                assert len(remaining)==1
                assumptions.add(-next(iter(remaining)));hints+=1
            assert conflict and idx not in clauses
            clauses[idx]=claim;additions+=1
            if not claim:empty=True;break
    assert empty
    print(i,len(base)//2,n,additions,hints,lfile.stat().st_size,flush=True)

if __name__=='__main__':
    for x in map(int,sys.argv[2:]):check(x,sys.argv[1])
