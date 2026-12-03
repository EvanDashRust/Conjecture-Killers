"""Adversarial rotations of 4/5-valent open blocks with a specified port deficit."""
import subprocess,sys,json
from time import perf_counter
from concurrent.futures import ProcessPoolExecutor
from rotation_incremental import compare,code_graph,HERE


def worker(item):
    i,code,mode=item;start=perf_counter()
    res,k,t,o=compare(code_graph(code),mode)
    return i,code,res,k,t,round(perf_counter()-start,2),o

if __name__=='__main__':
    n,d=map(int,sys.argv[1:3]);mode=sys.argv[3]
    assert (5*n-d)%2==0
    m=(5*n-d)//2
    cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd4D5 {n} {m}:{m}'
    run=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],capture_output=True,text=True,check=True)
    rows=run.stdout.splitlines()
    tag=f'deficit_{n}_{d}_{mode}'
    print('hosts',len(rows),flush=True)
    with (HERE/(tag+'.log')).open('w')as f,ProcessPoolExecutor(max_workers=min(4,len(rows)))as pool:
        for i,code,res,k,t,sec,o in pool.map(worker,[(i,c,mode)for i,c in enumerate(rows)]):
            print(i,code,res,k,t,sec,file=f,flush=True)
            if o:
                print('internally obstructing block',i,code,k,t,sec,flush=True)
                (HERE/f'{tag}_{i}.json').write_text(json.dumps(dict(code=code,rotation=o)))
    print('complete',len(rows),flush=True)
