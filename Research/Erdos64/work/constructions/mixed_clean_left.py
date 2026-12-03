from mixed_clean_probe import *
for h,d in [(3,2),(4,1),(5,1)]:
 failed=[]
 for r,att,K,J in product(ports,['7','15'],range(h),range(d)):
  k=K+(att=='15' and r==2);reg=int(att=='15' and r!=2)
  if 3*k+reg>=h:continue
  ok,miss=fixed(h,d,r,att,K,J)
  if not ok or miss:failed.append((r,att,K,J,len(miss),miss))
 print(h,d,'fails')
 for x in failed:print(x)
