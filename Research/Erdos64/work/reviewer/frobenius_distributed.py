"""Finite gap-compression check for two alternating odd laps in the augmentation module."""
from itertools import combinations
from math import gcd


def literal(m,k):
    # P, Q, offsets use integral m-dimensional coordinates modulo constants.
    P=[(i%2,1) for i in range(m)];Q=[]
    for i in range(m):
        a=1-i%2
        if 1<=i<=k:Q.extend(((a,1),(1-a,-1)))
        Q.append((a,1))
    inverse=lambda word: [(a,-d) for a,d in word[::-1]]
    W=P+Q+inverse(P)+inverse(Q)
    assert len(W)==4*(m+k) and all(a!=b for (a,_),(b,_) in zip(W,W[1:]+W[:1]))
    levels=[[] for _ in range(m)];X=[0]*m;h=0
    for a,d in W:
        levels[h].append(tuple(X))
        if a:X[(h if d==1 else h-1)%m]+=d
        h=(h+d)%m
    assert h==0 and len(set(X))==1
    return levels


def certificate(m,k):
    z=range(m);A=tuple(x%2 for x in z)
    B=tuple((1-x%2)+((1 if x%2==0 else -1) if 1<=x<=k else 0) for x in z)
    add=lambda a,b:tuple(x+y for x,y in zip(a,b))
    F=[[(0,)*m,A,B,add(A,B)]]
    for h in range(1,m):
        P=tuple(int(x<h and x%2) for x in z)
        Q=tuple(int(x<h and not x%2)+int(1<=x<h and x<=k)*(1 if x%2==0 else -1) for x in z)
        S=[Q]
        if h<=k:S.append(tuple(v+int(x==h)*(1 if h%2==0 else -1) for x,v in enumerate(Q)))
        if 1<=h-1<=k:S.append(tuple(v-int(x==h-1)*(1 if (h-1)%2==0 else -1) for x,v in enumerate(Q)))
        F.append([P,add(P,B),*S,*(add(A,v) for v in S)])
    literal_rows=literal(m,k)
    hist={}
    for Z,Y in zip(F,literal_rows):
        assert sorted(Z)==sorted(Y)
        for u,v in combinations(Z,2):
            w=[x-y for x,y in zip(u,v)]
            g=gcd(*(x-w[0] for x in w))
            assert g and not g&(g-1),(m,k,g)
            hist[g]=hist.get(g,0)+1
    return hist


if __name__=='__main__':
    H={};cases=0
    for m in range(5,18,2):
        for k in range(1,m-1,2):
            for g,n in certificate(m,k).items():H[g]=H.get(g,0)+n
            cases+=1
    print('compressed odd (m,k) cases',cases,'same-height difference gcds',H)
