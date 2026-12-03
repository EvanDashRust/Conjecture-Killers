"""Cross-check the two native path filters against direct Python path DFS."""
from pathlib import Path
import subprocess
import ctypes as ct
import importlib.util
import random

base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('seed',base/'2026-11-28_root_seed.py')
seed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)
source=(base/'2026-11-28_root_mitm.c').read_text()
source+='''
__declspec(dllexport) bits allowed(Census *s,int origin,bits valid,int q,int root,int checker) {
   bits l=1ull<<q;
   if(checker) return compatibleEndpoints(s,origin,valid,root ? 0 : l,root ? l : 0);
   endpoints(s,origin,1ull<<origin,0,q,&valid,root ? 0 : l,root ? l : 0);
   return valid;
}
'''
cp=base/'2026-11-28_root_paths_control.c'
cp.write_text(source)
tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.36.0','--print-prefix'],text=True).strip())
subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld',
    '-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(cp),'-o',str(cp.with_suffix('.dll'))],check=True)
dll=ct.CDLL(str(cp.with_suffix('.dll')))
dll.allowed.argtypes=[ct.POINTER(seed.Census),ct.c_int,ct.c_ulonglong,ct.c_int,ct.c_int,ct.c_int]
dll.allowed.restype=ct.c_ulonglong
rng=random.Random(64)
trials=0
with_witness=0
for t in range(60):
    n=rng.choice([10,17,25,35,39,43])
    p=list(range(n))
    rng.shuffle(p)
    adj=[set() for i in p]
    def link(i,j):adj[i].add(j);adj[j].add(i)
    for i in p:link(p[i],p[(i+1)%n])
    degree_three=rng.sample(p,2*(n//4))
    for i,j in zip(degree_three[::2],degree_three[1::2]):
        if j not in adj[i]:link(i,j)
    a=next(i for i in p if len(adj[i])<=2)
    state=seed.Census(n=n)
    for i, ns in enumerate(adj): state.adj[i]=sum(1<<j for j in ns)
    for q in [4,6,8,10,16,18,32,34]:
        if q>n:continue
        for root_only in [False,True]:
            potential={v for v in p if v!=a and v not in adj[a]}
            valid=set(potential)
            def dfs(v,used,need):
                if need==0:
                    if not root_only or 0 in used: valid.discard(v)
                    return
                for j in adj[v]-used: dfs(j,used|{j},need-1)
            dfs(a,{a},q-1)
            wanted=sum(1<<i for i in valid)
            domain=sum(1<<i for i in potential)
            for c in (0,1):
                got=dll.allowed(state,a,domain,q,root_only,c)
                if got!=wanted:raise RuntimeError((t,a,q,root_only,c,got,wanted))
            trials+=1
            with_witness+=valid!=potential
print('path tests',trials,'tests with at least one witness',with_witness)
