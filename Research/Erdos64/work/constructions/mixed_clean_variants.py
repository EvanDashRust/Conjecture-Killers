from mixed_clean_probe import *
def choices(a,b,r,k):
 out={};lens=set()
 for p in path_list(H,w,a,b):
  sig=sum(int((i,j)==edge)-int((j,i)==edge)for i,j in zip(p,p[1:]))
  if sig!=k:continue
  lens.add(len(p))
  for z in p:
   if r in p and z!=r:continue
   for q in path_list(H,(w-set(p))|{z},r,z):out.setdefault(len(p)+2*(len(q)-1),(p,q))
 return lens,out
def exits(h,d,r,att,K,J,creg=0,ireg=0):
 a,b=[i for i in ports if i!=r];T=stems();options=[]
 if att=='15':options=[choices(a,b,r,k)for k in [-1,0,1]]
 else:options=[(set(range(4,8)),ring_turn(a,b,r))]
 k=K+int(att=='15' and r==2)
 if 3*k+creg+int(att=='15' and r!=2)>=h:return []
 L=4*(h-1)+2*K;U=7*(h-1)+7*K+creg
 p=4*(d-1)+2*J;q=7*(d-1)+7*J+ireg
 bad=[]
 for (e,s),TT in T.items():
  if not any(powers(sumset(S,set(range(L,U+1)))) and any(powers(range(t+c+2+2*i+L,t+c+2+2*i+U+1))for t,c,i in product(TT,E,range(p,q+1)))for S,E in options):bad.append((e,s))
 return bad
if __name__=='__main__':
 for h,d in [(3,2),(5,1)]:
  for r,att,K,J in product(ports,['7','15'],range(h),range(d)):
   bad=exits(h,d,r,att,K,J)
   if bad:print(h,d,r,att,K,J,len(bad),bad[:3])
