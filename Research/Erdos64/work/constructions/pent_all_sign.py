from pent_degree_defects import cycles,code_graph,HERE
import json
from itertools import combinations
for n in [6,10]:
 data=json.loads((HERE/f'pent_all_{n}_one.json').read_text())['bad'][0];g=code_graph(data['g6']);ords=[set(map(tuple,o))for o in data['orders']]
 es={e:i for i,e in enumerate((v,w) for v,a in enumerate(g) for w in a if v<w)}
 basis={};hist={};con=None
 for cyc in cycles(g,set(range(n))):
  ns=tuple(c[0] for c in cyc);bad=sum((a,b)not in ords[v]for v,a,b in cyc);hist[bad]=hist.get(bad,0)+1
  if bad!=2 or con:continue
  bit=sum(1<<es[tuple(sorted((u,v)))] for u,v in zip(ns,ns[1:]+ns[:1]));rhs=1;rows={ns}
  while bit:
   top=bit.bit_length()-1
   if top not in basis:basis[top]=(bit,rhs,rows);break
   old,o,rr=basis[top];bit^=old;rhs^=o;rows^=rr
  else:
   if rhs:con=rows
 print(n,data['g6'],hist,'odd dependency',con)
