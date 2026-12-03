from one_pent_turn import force,code_graph,HERE
import subprocess,json
data=subprocess.check_output(['wsl','-d','TheoremFactory-Checker','--','cat','/tmp/erdos64_bare_defects.g6'],text=True).splitlines()
out=[]
for row in data:
 r,n,k=force(code_graph(row),5)
 out.append(dict(graph6=row,badRotation=r,cycles=n,rounds=k))
print(len(data),sum(x['badRotation'] is not None for x in out))
(HERE/'pent_two_free_defects_n14.json').write_text(json.dumps(out,indent=1))
