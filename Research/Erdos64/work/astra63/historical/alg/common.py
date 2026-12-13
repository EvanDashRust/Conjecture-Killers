def read(ms):
 b=[set()]+[{j for j in range(len(ms)+1) if m>>j&1} for m in ms]
 n=len(b); a=[set(x) for x in b]; a[0]={1,n-1};a[1].add(0);a[n-1].add(0)
 return a,b
def paths(a,s,t,p=()):
 if s==t:yield p+(s,);return
 for x in a[s]:
  if x not in p: yield from paths(a,x,t,p+(s,))
def cycles(a):
 c=set()
 for i in range(len(a)):
  for j in a[i]:
   for p in paths(a,i,j):
    if len(p)>2:c.add(len(p))
 return sorted(c)
