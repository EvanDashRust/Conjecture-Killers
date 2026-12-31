"""Exact local certificate for tagged_tree_payment.md.
The supplied integer table needs no optimization library.
"""
from itertools import combinations_with_replacement
from functools import lru_cache
from pathlib import Path
from check_mark_table import bridge, block, mask

LOW=254
B,C=256,512

def legal(a):
    return (not a&B or a&6==6) and (not a&C or a&12==12)

@lru_cache(None)
def avoids(a,b):
    return all(not (a>>i&1 and b>>(j-i)&1) for j in (2,6,14) for i in range(j+1))

def shift(a,e):
    return ((a<<1)&(LOW|C)) if e else a

def load():
    alpha=[a for a in range(0,1024,2) if legal(a)]
    compatible={a:[h for h in alpha if avoids(a&LOW,h&LOW)]for a in alpha}
    data=Path(__file__).with_name('tagged_tree_values.txt').read_text().split()
    keys=[(a,h) for a in alpha for h in compatible[a]]
    assert len(keys)==len(data)
    T=dict(zip(keys,map(int,data)))
    print('alphabet',len(alpha),'indices',len(keys))
    return alpha,compatible,T

def check_stars(alpha,compatible,T):
    lowest=min(T[0,h]for h in alpha)
    assert lowest>=-1500
    roots=joins=0
    for a,b in combinations_with_replacement(alpha,2):
        if b not in compatible[a]:continue
        for c in compatible[a|b]:
            if c<b:continue
            assert T[a,b|c]+T[b,a|c]+T[c,a|b]<=0
            roots+=1
        for e in [0,1]:
            out=shift(a|b,e)
            for q in compatible[out]:
                c=shift(q,e)
                if not avoids((a|b)&LOW,c&LOW):continue
                assert T[a,b|c]+T[b,a|c]<=T[out,q]
                joins+=1
    print('root triples',roots,'directed transmissions',joins,'least empty',lowest)

def arms(compatible,T):
    low=10**6
    count=0
    for w,D in bridge+block:
        a=mask(D)
        for h in compatible[a&LOW]:
            if not avoids(a,h&LOW):continue
            low=min(low,T[a&LOW,h]-1000*w)
            count+=1
    print('unilateral checks',count,'margin',low)
    assert low>=50

def ok_two(h,k):
    if h&k&10==10:return False
    if h&C and k&4 and (not k&B or k&C):return False
    if k&C and h&4 and (not h&B or h&C):return False
    if h&2 and k&8 and bool(h&B)!=bool(k&C):return False
    if k&2 and h&8 and bool(k&B)!=bool(h&C):return False
    return True

def strings(compatible,T):
    N=Q=0
    minimum=10**6
    for n in range(1,13):
        for d in range(1<<n):
            if d&(d<<2) or d&(d<<6):continue
            w=3*d.bit_count()-2*n
            if w<=-4:continue
            l=d<<1
            r=mask(n-i for i in range(n) if d>>i&1)
            tag=B if d==3 and n==2 else 0
            a=(l&LOW)|tag
            b=(r&LOW)|tag
            N+=1
            for h in compatible[a]:
                if not avoids(l,h&LOW):continue
                for k in compatible[b]:
                    if not avoids(r,k&LOW):continue
                    if n==1 and not ok_two(h,k):continue
                    margin=T[a,h]+T[b,k]-1000*w
                    if margin<minimum:minimum=margin
                    if margin<60:raise AssertionError((n,d,w,a,b,h,k,margin))
                    Q+=1
    print('literal strings',N,'end contexts',Q,'margin',minimum)

def main():
    alpha,adj,T=load()
    check_stars(alpha,adj,T)
    arms(adj,T)
    strings(adj,T)
    print('tagged tree inequalities passed')

if __name__=='__main__':
    main()
