from functools import cache
from itertools import permutations
from collections import Counter
@cache
def norm(a):
 return min(tuple(sum(1<<p[i] for i in range(4) if x>>i&1) for x in a) for p in permutations(range(4)))
def data():
 for ln in open('raw'):
  s=tuple(map(int,ln.split()))
  x,y=s[:6],s[6:]
  yield norm(x),norm(y)
if __name__=='__main__':
 for key in (0,3,4):
  c=Counter(x for x,y in data() if x[5].bit_count()==key)
  print(len(c),c.most_common(15))
 c=Counter(tuple(a.bit_count() for a in x) for x,y in data() if x[5]==0)
 print(c)
 for x,y in data():
  if x[5]==0: print(x,y); break
