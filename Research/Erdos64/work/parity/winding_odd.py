from winding_twist_pair import *
from functools import lru_cache
from itertools import combinations_with_replacement
POW=[1<<i for i in range(2,12)]
def opts(a,b,K,r,s):
    return [(k,j) for k,j in product(range(1,K+1),repeat=2)
        if any(w+8*r+4*s<=p<=w+14*r+14*s for c,x in a for f,y in b
                for w in [k*c+j*f+2*(x+y+1)] for p in POW)]
@lru_cache(None)
def lattice_models(K):
    Z=[];ot=range(-K,K+1)
    Z.append(('free',frozenset({(0,0)}),None,None))
    for x in range(K+1):
        for y in ot:
            if not ((x>0 or x==0 and y>0) and gcd(x,y)%2):continue
            pts=frozenset((a,b)for a,b in product(ot,repeat=2)if a*y==b*x and ((a%x==0)if x else b%y==0))
            Z.append((('line',x,y),pts,x if y==0 else None,y if x==0 else None))
    for i in range(1,2*K*K+1,2):
        for j in range(1,(2*K*K)//i+1,2):
            for r in range(i):
                m=i;q=j*i//gcd(i,r)
                if m==1 or q==1:continue
                pts=frozenset((a,b)for a,b in product(ot,repeat=2)if b%j==0 and (a-b//j*r)%i==0)
                Z.append(((i,r,j),pts,m,q))
    return Z
def covered(L,U,o):
    if o is None:return False
    return (1<<(L*o-1).bit_length())<=U*o
@lru_cache(None)
def survivors(K,intervals):
    a,b,c,d=intervals;ms=[]
    for name,Z,m,n in lattice_models(K):
        if (1,0)in Z or (0,1)in Z or covered(a,b,m)or covered(c,d,n):continue
        ok={(k,j)for k,j in product(range(1,K+1),repeat=2)if valid(k,j,lambda u,v:(u,v)in Z)}
        ms.append((name,ok))
    return ms
if __name__=='__main__':
 import sys
 K=int(sys.argv[1]);kinds=(('A7',CENT,(5,7)),('H15',[(5,6)],(9,15)))
 for (t,es,lo),(v,fs,hi) in combinations_with_replacement(kinds,2):
    A={tuple(sorted(rooted(t,e,s)))for e in es for s in range(3)};B={tuple(sorted(rooted(v,f,s)))for f in fs for s in range(3)}
    hard=survivors(K,lo+hi)
    for r in range(8):
        out=[]
        for s in range(r+1):
            neg=set()
            for a,b in product(A,B):
                rr=set(opts(a,b,K,r,s))
                neg.update(str(name)for name,ok in hard if not rr&ok)
            if neg:out.append((s,len(neg),sorted(neg)[:2]))
        print(t,v,'distance',r+1,'failure',out,flush=True)
