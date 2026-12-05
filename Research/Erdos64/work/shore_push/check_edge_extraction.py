"""Check every minimum-neighborhood choice on connected catalog graphs through eight."""
from itertools import combinations
from pathlib import Path

from check_primitive_torso import sites, unpack


def neighborhood(g,s):
    n=0
    for x in sites(s):
        n|=g[x]
    return n&~s


def check(g):
    full=(1<<len(g))-1
    options=[s for s in range(1,full+1)if neighborhood(g,s).bit_count()<=2]
    k=min(s.bit_count()for s in options)
    assert k>=2
    total=artificial=0
    for s in options:
        if s.bit_count()!=k:continue
        t=neighborhood(g,s); vertices=s|t
        a=list(g)
        if t.bit_count()==2:
            i,j=sites(t)
            if not a[i]>>j&1:artificial+=1
            a[i]|=1<<j
            a[j]|=1<<i
        assert vertices.bit_count()>=4
        for b in range(3):
            for rem in combinations(sites(vertices),b):
                rest=vertices&~sum(1<<i for i in rem)
                reached=rest&-rest
                while True:
                    new=reached|(neighborhood(a,reached)&rest)
                    if new==reached:break
                    reached=new
                assert reached==rest
        total+=1
    return total,artificial


def main():
    folder=Path(__file__).resolve().parents[1]/"constructions"
    for n in range(4,9):
        count=pieces=virtual=0
        for token in (folder/f"graph{n}c.g6").read_bytes().splitlines():
            g=unpack(token)
            if min(a.bit_count()for a in g)<3:continue
            count+=1
            t,v=check(g);pieces+=t;virtual+=v
        print(f"order {n}, graphs {count}, minimizing sets {pieces}, added edges {virtual}")
    # Two diamonds share their nonadjacent tips 0 and 1. Each external
    # neighbor of the minimizing set {2,3} has two contacts with that set.
    g=[0]*6
    for u,v in [(2,3),(4,5)]+[(u,v)for u in (0,1)for v in range(2,6)]:
        g[u]|=1<<v;g[v]|=1<<u
    s=(1<<2)|(1<<3)
    assert neighborhood(g,s)==3 and all((g[v]&s).bit_count()==2 for v in (0,1))
    assert check(g)[1]>0
    print("Repeated contacts certified; no singleton qualifies at minimum degree three")


if __name__=="__main__":
    main()
