"""A family of subcubic examples with longest prescribed path and private variable ears.
Only nearly-full degrees along the spine are claimed.
"""
from collections import Counter
from itertools import combinations_with_replacement

LABELS=(8,24,56)
MOD=128
CUT=4096

def hit(n):
    return n>=4 and n&(n-1)==0

def residue(s):
    for a in LABELS:
        if all((2*s-a-b)%MOD>4 for b in (0,)+LABELS):
            return a
    raise AssertionError(s)

def upper_res(n,a):return n+(a-n)%MOD
def slot(s,mode):
    assert s>=2 and s%2==0
    if s<CUT:return (1,),None
    a=residue(s)
    if mode=='steady':
        r,t=a,a+MOD
    else:
        D=1<<(s.bit_length()-1)
        A=s//(D//16)*(D//16)
        r=upper_res((A+9)//10,a)
        t=upper_res((4*A+4)//5,a)
    gains=tuple(base+i for base in (r,t)for i in range(3))
    for g in (6,7):
        x=s-r-2-g;y=s-t-2-g
        if not hit(x+y):break
    assert y>128 and x>y
    assert all(s-h>128 and h>0 and not hit(s-h) for h in gains)
    if mode!='steady':assert s-r>3*(s-t-2)
    return gains,(x,y,g)

def check_local(s,mode):
    A,(x,y,g)=slot(s,mode)
    G=[set(),set()]
    def add(a,b):
        assert a!=b and a not in G[b]
        G[a].add(b);G[b].add(a)
    def site():
        G.append(set());return len(G)-1
    def chain(a,b,h):
        L=[a]+[site()for _ in range(h-1)]+[b]
        for u,v in zip(L,L[1:]):add(u,v)
        return L
    c,d=site(),site()
    left=chain(0,c,5)
    for i in (1,3):chain(left[i],left[i+1],2)
    chain(d,1,g-5)
    chain(c,d,x);chain(c,d,y)
    assert len(G[0])==len(G[1])==1 and all(2<=len(g)<=3 for g in G[2:])
    S=[]
    def rec(u,v,L):
        if u==1:S.append(L);return
        for w in G[u]:
            if w!=v and w not in used:
                used.add(w);rec(w,u,L+1);used.remove(w)
    import sys
    sys.setrecursionlimit(10*s)
    used={0};rec(0,None,0)
    assert {s-t for t in S}==set(A)
    assert not hit(x+y)
    return len(G)

def check():
    pairs=list(combinations_with_replacement((0,)+LABELS,2))
    supports=[{(a+b+i)%MOD for i in range(5)} for a,b in pairs]
    assert sum(map(len,supports))==len(set.union(*supports))
    for s in range(0,128,2):residue(s)
    print('Residue pairs',len(pairs),'even classes tested',64)
    for mode in ('steady','spread'):
        print('Example local order',mode,check_local(4096,mode))
        savings={0}
        for s in range(2,262145,2):
            menu,_=slot(s,mode)
            if s<=8192:assert not any(hit(2*s-a-b) for a in menu for b in savings)
            savings.update(menu)
            if s in (4096,16384,65536,262144):
                print(mode,s,len(savings))
        assert mode!='steady' or len(savings)<=20
if __name__=='__main__':
    assert __debug__
    check()
