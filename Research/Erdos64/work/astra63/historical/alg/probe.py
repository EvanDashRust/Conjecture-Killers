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
for l in open('large.out'):
 if not l.startswith('17 it 1707'):continue
 n=17
 a,b=read(list(map(int,l.split(' B ')[1].split())))
 for i in range(n):print(i,a[i])
 for s in (1,n-1):
  for j in range(1,n):
   if j==s:continue
   p=list(paths(b,s,j));print(s,j,sorted(set(len(x)-1 for x in p)),[x[-2] for x in p if len(x)==8])
 print('cycles',cycles(a));print('clone external',set(len(p)-1 for p in paths(a,3,6) if 4 not in p))
