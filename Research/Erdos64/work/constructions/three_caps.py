"""Enumerate independent fixed-vertex caps of cyclic three-sheet covers."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import ctypes as C,json,sys,subprocess
from time import perf_counter
from fused import code_graph
HERE=Path(__file__).parent
lib=C.CDLL(str(HERE/'three_caps.dll'))

def run(n,target):
    command=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd2D3 {n}'
    out=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',command],capture_output=True,text=True,check=True)
    counts=Counter();rem=Counter();caps=Counter();examples=[];star=perf_counter()
    for code in out.stdout.splitlines():
        g=code_graph(code);edges=[(a,b)for a in range(n)for b in sorted(g[a])if a<b]
        flat=(C.c_int*(2*len(edges)))(*(x for e in edges for x in e))
        t=lib.init(n,flat,len(edges))
        if t==0:continue
        counts[t]+=1
        if lib.pathBarrier(target):continue
        rem[t]+=1;example=C.c_int(-1);nc=lib.enumerate(target,C.byref(example));assert nc>=0
        if nc:
            caps[t]+=nc;examples.append(dict(code=code,ports=t,clean=nc,word=example.value))
    result=dict(n=n,target=target,modules=counts,passed_terminal_paths=rem,clean_caps=caps,examples=examples)
    (HERE/f'three_caps_{n}_{target}.json').write_text(json.dumps(result))
    print(n,target,sum(counts.values()),'after terminal paths',sum(rem.values()),'safe',sum(caps.values()),'s',round(perf_counter()-star,2),flush=True)

if __name__=='__main__':
    target=int(sys.argv[1])
    for n in map(int,sys.argv[2:]):run(n,target)
