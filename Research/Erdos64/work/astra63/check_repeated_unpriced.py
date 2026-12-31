"""Small controls for sign-injectivity, monotone list billing and the affine cover."""
from random import Random
from itertools import combinations

def increasing_data(X,Y,p):
    m=len(X)
    assert len(p)==m==len(Y)
    groups={}
    for i,(x,y,c)in enumerate(zip(X,Y,p)):
        groups.setdefault(y,[]).append(i)
    for I in groups.values():
        for d in (-1,1):assert len({X[i]+d*p[i]for i in I})==len(I)
    lengths={x+y+c for x,y,c in zip(X,Y,p)}
    anchors=[max(p[i]for i in I)for I in groups.values()]
    Z=sum(anchors)if not len(anchors)%2 else sum(anchors)-min(anchors[0],anchors[-1])
    if len(anchors)>1: assert 2*Z>=sum(anchors)
    if len(anchors)==1:assert len(lengths)==m
    assert m*m<=10000*len(lengths)*(m+Z)
    A=m+4*Z
    # Radius A n_j/m and physical locations scaled by m.
    ar=[]
    for I in groups.values():
        if m*max(p[i]for i in I)>A*len(I):continue
        v=X[I[-1]]+Y[I[-1]]
        out=[i for i in I if X[i]+Y[i]+p[i]>v]
        if len(out)*8<len(I):continue
        r=A*len(I)
        for i in out:
            assert abs(X[i]+Y[i]-v)*m<=r and abs(X[i]+Y[i]+p[i]-v)*m<=r
        ar.append((r,v*m,out))
    chosen=[]
    for r,v,I in sorted(ar,reverse=True):
        near=next(((R,w)for R,w,J in chosen if abs(v-w)<=r+R),None)
        if near is None:
            chosen.append((r,v,I))
            continue
        R,w=near
        for i in I:assert abs((X[i]+Y[i])*m-w)<=3*R
    assert sum(len(I)for r,v,I in chosen)<=len(lengths)

def cover(offers):
    plus=set()
    minus=set()
    take=set()
    for i,(x,y,pp)in enumerate(offers):
        for p in pp:
            if (y,x+p)not in plus and (y,x-p)not in minus:
                plus.add((y,x+p));minus.add((y,x-p));take.add(i);break
    assert len(take)==len(plus)==len(minus)
    for i,(x,y,pp)in enumerate(offers):
        if i not in take:
            assert all((y,x+p)in plus or (y,x-p)in minus for p in pp)
    return len(offers)-len(take)

rng=Random(640131)
covered=0
for j in range(1000):
    n=rng.randint(3,100)
    X=sorted(rng.sample(range(30*n),n))
    Y=sorted(rng.randrange(1+rng.randint(1,n//3))for _ in range(n))
    p=[]
    for i in range(n):
        c=rng.randint(1,3*n)
        while any(Y[l]==Y[i]and abs(p[l]-c)==X[i]-X[l]for l in range(i)):
            c+=1
        p.append(c)
    increasing_data(X,Y,p)
    offers=[(x,y,[100*n-x,x+200*n])for x,y in zip(X,Y)]
    covered+=cover(offers)
print("weakly ordered systems",1000,"remaining records checked in affine covers",covered)
for j in range(1,26):
    n=j*10
    X=list(range(n))
    Y=[i//10 for i in X]
    p=[n-10*(i//10) for i in X]
    increasing_data(X,Y,p)
print("tied staircase systems",25)
