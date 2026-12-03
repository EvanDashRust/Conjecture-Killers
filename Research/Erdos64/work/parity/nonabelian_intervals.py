from nonabelian_rectangle import *
from fractions import Fraction
def typed():
    out={}
    for T,geoms in alltypes().items():
        for k,u,v,s in geoms:
            h=graph6(LIB[k]).copy();h[u]^=1<<v;h[v]^=1<<u
            L=frozenset(len(p)for p in path_list(h,set(range(len(h))),u,v))
            out.setdefault((T,L),[]).append((k,u,v,s))
    return out
def intervals(T):
    ans=[]
    for x in sorted(T):
        if ans and ans[-1][1]==x-1:ans[-1]=(ans[-1][0],x)
        else:ans.append((x,x))
    return ans
def union(J):
    ans=[]
    for l,u in sorted(J):
        if ans and ans[-1][1]>=l:ans[-1]=(ans[-1][0],max(u,ans[-1][1]))
        else:ans.append((l,u))
    return ans
def test(A,B,r,s,K):
    T,L=A;V,W=B
    Rs=[]
    base=plus(plus(T,V),range(4+8*r+4*s,5+14*r+14*s))
    a=base
    for k in range(1,K+1):
        b=a
        for j in range(1,K+1):
            Rs.extend((l<<e,u<<e)for l,u in intervals(b)for e in range(9))
            b=plus(b,W)
        a=plus(a,L)
    I=union(Rs)
    return next(((l,u)for l,u in I if u>=2*l),None)
def go(K):
    rows=typed();bad=[]
    for r in range(4):
        for s in range(r+1):
            for A,B in combinations_with_replacement(rows,2):
                if not test(A,B,r,s,K):bad.append((rows[A][0],rows[B][0],r,s))
    print(K,'types',len(rows),'fail',len(bad),bad[:8],flush=True)
if __name__=='__main__':
    import sys
    for k in map(int,sys.argv[1:]):go(k)
