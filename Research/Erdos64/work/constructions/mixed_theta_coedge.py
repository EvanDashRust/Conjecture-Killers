from h7_ring_endgames import reduc
from mixed_theta_cases import fail
from h7_single_active_ring import E
from itertools import product,combinations
for e,ab in product(E,combinations(range(3),2)):
 D=fail(7,2,e,ab)
 if D:
  m,w=D[-1];k=0 if w==0 else (1 if w==1 else -1)
  result=reduc(e,ab,(-k,1))
  print(e,ab,k,'coedge',result[0]if result else None)
