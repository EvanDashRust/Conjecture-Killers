from pent_degree_defects import solve,code_graph,HERE
import json, subprocess, sys
n=int(sys.argv[1]);cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd5D5 {n}'
rows=subprocess.check_output(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],text=True).splitlines()
print('hosts',len(rows),flush=True);bad=[];tot=0
# degree-defects cycle finder requires len>=4 and would miss triangles. Suppressing them only weakens UNSAT.
for i,r in enumerate(rows):
 s,k=solve(code_graph(r),n);tot+=k
 if s is not None:
  bad.append({'g6':r,'orders':s});break
 if i%100==0:print(i,flush=True)
(HERE/f'pent_all_{n}_one.json').write_text(json.dumps(dict(hosts=len(rows),checked=i+1,bad=bad,cycles=tot)))
print('tested',i+1,'failures',len(bad),flush=True)
