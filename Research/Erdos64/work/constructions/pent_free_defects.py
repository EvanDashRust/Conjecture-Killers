from one_pent_turn import force,code_graph,HERE
import subprocess,json,sys
n=int(sys.argv[1]);b=int(sys.argv[2]);data=subprocess.check_output(['wsl','-d','TheoremFactory-Checker','--','sh','-c',f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-genbg -qcd5:2D5:3 {n} {b} {5*n}:{5*n}'],text=True).splitlines()
out=[];print(len(data),flush=True)
for i,row in enumerate(data):
 r,t,k=force(code_graph(row),n)
 out.append(dict(graph6=row,badRotation=r,cycles=t,rounds=k))
 if r:break
print(len(out),sum(x['badRotation'] is not None for x in out))
(HERE/f'pent_free_defects_{n}_{b}.json').write_text(json.dumps(dict(total=len(data),checked=out)))
