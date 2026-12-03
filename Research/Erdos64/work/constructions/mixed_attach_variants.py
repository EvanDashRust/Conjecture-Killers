from mixed_clean_probe import *
for r in ports:
 a,b=[i for i in ports if i!=r]
 for k in [-1,0,1]:
  S=set();R=set()
  for p in path_list(H,w,a,b):
   count=sum(int((i,j)==edge)-int((j,i)==edge)for i,j in zip(p,p[1:]))
   if count!=k:continue
   S.add(len(p))
   for z in p:
    if r in p and r!=z:continue
    for q in path_list(H,(w-set(p))|{z},r,z):R.add(len(p)+2*(len(q)-1))
  print(r,k,sorted(S),sorted(R))
