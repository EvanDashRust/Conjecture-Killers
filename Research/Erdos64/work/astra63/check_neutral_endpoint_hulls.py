"""Finite checks for neutral_endpoint_hulls. No comparison test."""
from random import Random
from itertools import combinations
rng=Random(699)
assert __debug__

def cross(I,J):
    a,b=I;c,d=J
    return a<c<b<d or c<a<d<b

def check(family,h,b):
    F=set(family); payload=[]
    while F:
        root=F.pop()
        data=[root]
        for I in data:
            adj={J for J in F if cross(I,J) or set(I)&set(J)}
            F-=adj
            data.extend(adj)
        pts={p for I in data for p in I}
        assert len({p%h for p in pts})==1
        payload.append((min(pts),max(pts),pts))
    for (a,z,X),(l,r,Y) in combinations(payload,2):
        if a>l:a,z,X,l,r,Y=l,r,Y,a,z,X
        assert z<l or a<l<r<z
        if a<l<r<z: assert all(x<l or x>r for x in X)
    W=sum(len(X) for _,_,X in payload)
    assert W==len({p for I in family for p in I})
    assert h*W<=3*b


def controls():
    runs=0
    for h in range(2,25):
        b=10*h+7
        cand=[(i,j) for i,j in combinations(range(b+1),2) if (i-j)%h==0]
        for _ in range(50):
            rng.shuffle(cand)
            keep=[]
            for I in cand:
                if all(not cross(I,J) or (I[0]-J[0])%h==0 for J in keep):
                    keep.append(I)
            check(keep+keep[:10],h,b);runs+=1
    print("repeated endpoints and hull forests",runs)
    # Same-residue intervals strictly nested across a different residue.
    annuli=[(0,100),(13,63),(20,30)]
    check(annuli,10,100)
    assert 13<20<30<63 and 0<13<63<100
    print("naive same-residue overlap negative control",annuli)


if __name__=="__main__":controls()
