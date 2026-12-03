"""Conjugate-copy dumbbell charges for arbitrary finite nilpotent deck groups."""
from nonabelian_intervals import *
from winding_twist_pair import rooted
def types3():
    out={}
    for (T,W),geoms in typed().items():
        for k,u,v,s in geoms:
            R=frozenset(c+2*d for c,d in rooted(k,(u,v),s))
            out.setdefault((T,W,R),[]).append((k,u,v,s))
    return out
def one(A,B,r,s,j):
    TA,WA,RA=A;TB,WB,RB=B
    T=TB
    for _ in range(1,j):T=plus(T,WB)
    # T+1 is the length of a twisted route through the other pole.
    base=plus(plus(RA,RA),frozenset(2*(z+1) for z in T))
    total=plus(base,frozenset(2*p for p in range(2+8*r+4*s,3+14*r+14*s)))
    return sorted(z for z in total if not z&(z-1))
def run():
    D=types3();bad=[];count=Counter()
    for r in range(4):
        for s in range(r+1):
            for A,B in product(D,repeat=2):
                succ=tuple(j for j in (1,2) if one(A,B,r,s,j))
                count[succ]+=1
                if not succ:bad.append((D[A][0],D[B][0],r,s))
    print('types',len(D),'all',sum(count.values()),'choices',count,'fail',bad)
if __name__=='__main__':
    from collections import Counter
    run()
