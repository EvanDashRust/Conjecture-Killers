"""Literal alternating Cayley cycles in affine groups over prime fields."""
import argparse
from itertools import product


def odd_lap_word(m):
    k=(1<<m.bit_length())-m
    P=[(j%2,1) for j in range(m)]
    Q=[(1-j%2,1) for j in range(m)]
    Q[1:1]=[(0,1),(1,-1)]*k
    inverse=lambda W:[(t,-d) for t,d in reversed(W)]
    return P+Q+inverse(P)+inverse(Q)


def verify_laps(m,p):
    # Cyclic coordinate shift acts on F_p^m modulo the all-ones vector.
    # For p primitive modulo the prime m this is the irreducible field model.
    W=odd_lap_word(m)
    assert all(a!=b for (a,_),(b,_) in zip(W,W[1:]+W[:1]))
    h=0;Z=[0]*m;seen=set()
    for a,d in W:
        phase=(h,tuple((x-Z[-1])%p for x in Z[:-1]))
        assert phase not in seen,(m,p,phase)
        seen.add(phase)
        if a:Z[(h if d==1 else h-1)%m]+=d
        h=(h+d)%m
    assert h==0 and all((x-Z[-1])%p==0 for x in Z)
    print('two odd laps',m,p,'alternating cycle',len(W),flush=True)


def graph(p,r,i):
    powers=[1]
    while powers[-1]*r%p!=1:powers.append(powers[-1]*r%p)
    m=len(powers)
    def label(a,e):return p*(e%m)+a%p
    N=p*m;A=[];B=[]
    for v in range(N):
        k,a=divmod(v,p)
        A.append((label(a,k+1),label(a,k-1)))
        B.append((label(a+powers[k],k+i),label(a-powers[(k-i)%m],k-i)))
    return A,B


def cycle(G,target,limit=3_000_000):
    A,B=G;nodes=0;path=[0];sels=[]
    def go(v,seen):
        nonlocal nodes
        nodes+=1
        if nodes>limit:raise TimeoutError
        E=A if len(path)%2 else B
        if len(path)==target:
            if 0 in E[v]:return sels+[E[v].index(0)]
            return
        for k,w in enumerate(E[v]):
            if seen>>w&1:continue
            path.append(w);sels.append(k)
            word=go(w,seen|1<<w)
            if word is not None:return word
            sels.pop();path.pop()
    try:word=go(0,1)
    except TimeoutError:return '?',nodes
    return (None if word is None else ''.join('-' if x else '+' for x in word)),nodes


def run(p,r):
    m=1
    while pow(r,m,p)!=1:m+=1
    for i in range(m//2+1):
        G=graph(p,r,i)
        d=4;rows=[]
        while d<=len(G[0]):
            w,n=cycle(G,d)
            rows.append((d,w,n))
            if w and w!='?':break
            d*=2
        print(p,r,m,i,rows,flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('values',type=int,nargs='+')
    parser.add_argument('--laps',action='store_true')
    arg=parser.parse_args();a=iter(arg.values)
    for p,r in zip(a,a):
        if arg.laps:verify_laps(p,r)
        else:run(p,r)
