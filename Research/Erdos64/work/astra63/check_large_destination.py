"""Local path and small-tile verification, no threshold assumptions."""
from random import Random
from itertools import combinations


def append_at_hit(path, a):
    # path starts at 0, ends at a-guard. Integers denote rail visits.
    i,j=a
    k=next(t for t,v in enumerate(path) if type(v) is int and v>=i)
    h=path[k]
    assert i<=h<j
    glued=path[:k]+list(range(h,j+1))
    assert len(set(glued))==len(glued) and glued[0]==0
    assert all(type(v) is not int or v<j for v in glued[:-1])


def test_glue(rng):
    for _ in range(6000):
        b=rng.randrange(2,40)
        j=rng.randrange(5*b+30,10*b+100)
        i=j-3*b-3
        path=[0]
        x=0
        while x<i:
            x+=rng.randrange(1,2*b+1)
            path.extend([("u",x),x])
        # Reverse along the unused rail back to the required site.
        path.extend(range(x-1,i-1,-1))
        append_at_hit(path,(i,j))
    print("first-hit prefix tests",6000)


def test_tiles(rng):
    # Select a maximum path in a chain of diamonds with
    # several competing terminal labels. Use its expensive
    # prefix and its cheap parallel prefix separately.
    witnesses=0
    for _ in range(2000):
        n=rng.randrange(3,12)
        D=[(rng.randrange(1,5),rng.randrange(5,10)) for j in range(n)]
        exits=[[(rng.randrange(1,10),rng.randrange(7)) for _ in range(rng.randrange(1,4))]
               for i in range(n+1)]
        gains=[sum(b for a,b in D[:i]) for i in range(n+1)]
        m,t,z=max((gains[i]+a,i,z) for i in range(n+1) for a,z in exits[i])
        assert t>=1
        for j in range(t):
            cut=m-gains[j]
            cheap=sum(a for a,b in D[:j])
            bylabel={}
            for i in range(j+1,t+1):
                for cost,label in exits[i]:
                    price=gains[i]-gains[j]+cost
                    assert price<=cut and price+cheap<=m
                    bylabel[label]=max(price,bylabel.get(label,0))
                    witnesses+=1
            assert bylabel[z]==cut
            assert all(v+gains[j]>gains[j] for v in bylabel.values())
            for a,b in combinations(bylabel,2):
                assert bylabel[a]+bylabel[b]<=2*cut
    print("multiple-destination suffix tests",witnesses)


if __name__=="__main__":
    r=Random(92721)
    test_glue(r)
    test_tiles(r)
