from itertools import combinations
from collections import Counter
def switches(seq):
 E={}
 for role in (0,1):
  for i,j in combinations(range(len(seq)),2):
   if seq[i][role]==seq[j][role]:
    E[2*i+role]=2*j+role
    E[2*j+role]=2*i+role
 assert len(E)==2*len(seq)
 V=set(E);R=[]
 while V:
  u=min(V);sites=[]
  while u in V:
   V.remove(u);V.remove(E[u]);sites.append(u)
   v=E[u];u=(v+1 if v&1 else v-1)%(2*len(seq))
  R.append(len(sites))
 return sorted(R)
a=[(0,2),(0,3),(1,3),(1,2)];b=[(x+4,y+4)for x,y in a]
def orders(x):
 for z in [x,x[::-1]]:
  for i in range(len(x)):
   yield z[i:]+z[:i]

if __name__=="__main__":
    cnt=Counter()
    must=[]
    for pos in combinations(range(8),4):
        single=0
        for x in orders(a):
            for y in orders(b):
                assert len(switches(x))>1 and len(switches(y))>1
                p=iter(x)
                q=iter(y)
                res=switches([next(p) if i in pos else next(q) for i in range(8)])
                single+=int(len(res)==1)
        cnt[single]+=1
        if single==64:
            must.append(pos)
    assert set(must)=={tuple(i for i in range(8) if (i-j)%4 in (0,1)) for j in range(4)}
    print(must)
    print(sorted(cnt.items()),sum(k*v for k,v in cnt.items()))
