"""Balanced theta word in all odd fixed-point-free abelian-by-C3 groups."""
from itertools import product
rot=[(1,0),(0,1),(-1,-1)]
def walk(W):
    a=b=j=0;points=[(0,0,0,0)]
    for i,arm in enumerate(W):
        s=1 if i%2==0 else -1
        h=(0,1,2)[arm]
        if arm==2:
            x,y=rot[(j if s==1 else j-h)%3];a+=s*x;b+=s*y
        j=(j+s*h)%3;points.append(((i+1)%2,j,a,b))
    return points
def score(W):
    P=walk(W)
    if P[0]!=P[-1]:return None
    P.pop()
    norms=set()
    for i,(s,r,a,b) in enumerate(P):
        for t,k,x,y in P[:i]:
            if (s,r)==(t,k):
                u,v=a-x,b-y;norms.add(u*u-u*v+v*v)
    return norms
def good(n):
    if not n:return False
    for p in [2,3]:
        while n%p==0:n//=p
    return n==1
def run(c):
    n=3*c;W=[0];occ=[1,0,0]
    def go():
        if len(W)==n:
            if W[-1]==W[0]:return
            norms=score(W)
            if norms is not None and all(map(good,norms)):return W.copy(),sorted(norms)
            return
        for a in range(3):
            if a==W[-1] or occ[a]>=c:continue
            occ[a]+=1;W.append(a);res=go();W.pop();occ[a]-=1
            if res:return res
    return go()
if __name__=='__main__':
    for c in (2,4):print(c,run(c),flush=True)
