from math import gcd
def good(n,d,e):
    return any((x&(x-1))==0 for a in (d,n-d) for b in (e,n-e) for x in (a+b+2,))
def avoid(n,pi):
    return all(not good(n,j-i,(pi[j]-pi[i])%n) for i in range(n) for j in range(i+1,n))
if __name__=='__main__':
    bad=[]
    for n in range(3,401):
        for k in range(1,(n+1)//2+1):
            if gcd(k,n)==1 and all(not good(n,t,(t*k)%n) for t in range(1,n//2+1)):bad.append((n,k))
    print('linear maps with no dyadic 2-spoke cycle',len(bad),bad[:30])
