"""Local controls for three_small_ports. No proof of the graph comparisons."""
from itertools import product
from random import Random
from collections import Counter
rng=Random(695)
assert __debug__


def table():
    # From the fixed two-spare classification only the following tip data
    # can have a nonvarying turn with omitted degree <=2.
    out=Counter()
    for d in product(range(1,7),repeat=3):
        if sorted(d)[1]==1 or max(d)<=2:
            possible=[i for i in range(3) if all(d[j]==1 for j in range(3) if j!=i)]
            for i in possible:
                if d[i]==1:out["three single incidences"]+=1
                else:
                    assert all(j==i or d[j]<=2 for j in range(3))
                    out["linked wings"]+=1
            if any(x>2 for x in d):assert len(possible)==1
    return dict(out)


def weak_counts():
    total=0
    for _ in range(5000):
        n=rng.randrange(1,90)
        R=sorted(rng.choices(range(n),k=n))
        C=sorted(rng.choices(range(n),k=n))
        ax=list(zip(R,C));e=sum(n-len(set(z)) for z in (R,C))
        holes=sum(max(z)-min(z)+1-len(set(z)) for z in (R,C))
        opts=[]
        for j in range(2):
            seen={}
            for i,p in enumerate(ax):
                seen.setdefault(p[j],[]).append(i)
            for row in seen.values():
                for a,b in zip(row,row[1:]):
                    if ax[b][1-j]-ax[a][1-j]>=2: opts.append((a,b))
        rng.shuffle(opts); used=set();pairs=0
        for a,b in opts:
            if {a,b}&used:continue
            pairs+=1
            used.update([a,b])
        assert 3*pairs<=2*e+3*holes
        total+=pairs
    return total


if __name__=="__main__":
    print("contact count table", table())
    print("paired losses with weak ties",weak_counts())
    assert all((p+q+1)%2 for p,q in product((2,4,8,16),repeat=2))
    print("adjacent arms of even power price need no loss")
    print("OK. Local controls only.")
