from pent_signed import solve
from rotation_incremental import HERE
import json
names={}
for n in (4,5,6):
 g=[set(range(n))-{v}for v in range(n)]
 s,k=solve(g);names['K'+str(n)]=(s,k);print('K',n,'counterexample',s is not None,'cycles',k,flush=True)
for n,m in ((3,3),(3,4),(4,4),(3,5),(4,5),(5,5)):
 g=[set(range(n,n+m))for _ in range(n)]+[set(range(n))for _ in range(m)]
 s,k=solve(g);names[f'K{n},{m}']=(s,k);print('K',n,m,'counterexample',s is not None,'cycles',k,flush=True)
(HERE/'pent_signed_templates.json').write_text(json.dumps(names))
