from math import comb
def certified(a,b):
    if a==b:return False
    if min(a,(2*(a+1))//3)<=40:return True
    num=comb(a,3)
    for s in range(3,min(a,40)+1):
        E=b*(comb(s,2)*(a-s)+2*comb(s,3))
        # E/num = sum of expected capped middle freedoms
        if E>(2*s)*num:return True
        # D integer: E[D]>2s-2 suffices for D>=2s-1.
        if s<=20 and E>(2*s-2)*num:return True
    return False
first=next((n,a,n-a) for n in range(7,1000)for a in range(3,(n+1)//2)if a<n-a and not certified(a,n-a))
print('first uncovered unbalanced profile',first)
for n in [110,115,118,120,121,122,123,124,125,130,150]:
 print(n,[(a,n-a)for a in range(3,(n+1)//2)if not certified(a,n-a)])
