"""Actual sumsets of internal passages, then unit links."""
from collections import Counter

F={1,4,5,6}
J={3,4,5,*range(9,15)}
def extend(A,B):return {x+y for x in A for y in B}

res=Counter()
for f in range(14):
    X={0}
    for _ in range(f):X=extend(X,F)
    for g in range(14):
        if g:X=extend(X,J)
        for p in range(36):
            U=extend(X,range(p,2*p+1))
            for z in range(int(p>0),p+1):
                j=f+g+z
                if j<3:continue
                if (f,g,p)==(2,0,1):assert 16-j in U
                if (f,g,p)==(0,1,2):assert 8-j in U
                for a in range(2*f+6*g+p,3*f+7*g+p+1):
                    if all(x in U for x in range(a,2*a+1)):
                        res['full']+=1
                    else:
                        assert (f,g,p) in [(2,0,1),(0,1,2)]
                        d=16 if f else 8
                        assert d-j in U
                        res['direct']+=1
print(sorted(res.items()))
