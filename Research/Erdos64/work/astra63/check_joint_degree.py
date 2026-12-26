"""Exact finite checks for degree charges over all original failed children.
A state uses the set of D depths and the untruncated W-child count.
We test triples even when the parent does not carry a decoration.
"""
from itertools import combinations, combinations_with_replacement

banned={2,6,14}


def combine(d,w,kids):
    if w and any(k[1] or k[2]>=2 for k in kids):
        return None
    wc=sum(x[1] for x in kids)
    if wc>=3:
        return None
    pools=([{0}] if d else [])+[{x+1 for x in i[0]} for i in kids]
    if any(a+b in banned for X,Y in combinations(pools,2) for a in X for b in Y):
        return None
    return frozenset().union(*pools),bool(w),wc


def full():
    marked={}
    heights=[]
    while True:
        acc={}
        for k in range(3):
            for ks in combinations_with_replacement(marked,k):
                for d,w in [(0,0),(1,0),(0,1),(1,1)]:
                    if d+w+k<2:
                        continue
                    z=combine(d,w,ks)
                    if z:
                        acc[z]=max(acc.get(z,0),1+sum(marked[x] for x in ks))
        assert all(acc.get(x,0)>=n for x,n in marked.items())
        if acc==marked:
            break
        heights.append(len(acc))
        marked=acc
    print("unpruned closure",heights,"max size",max(marked.values()))
    # A putative larger branching at any joint would realize these
    # restrictions on any three of its children.
    good3=[ks for ks in combinations_with_replacement(marked,3) if combine(0,0,ks)]
    print("three simultaneously allowed children",len(good3))
    assert not good3 and max(marked.values())==16
    for k in range(3):
        for d,w in [(0,0),(1,0),(0,1),(1,1)]:
            good=[ks for ks in combinations_with_replacement(marked,k)
                  if combine(d,w,ks) is not None]
            largest=max([sum(marked[x] for x in ks) for ks in good],default=-1)
            if good:
                print("children",k,"D",d,"W",w,"configurations",len(good),
                      "largest total",largest,"incidences <=",k+d+2*w)
                assert k+d+2*w<=3 and largest<=16
    print("PASS. Tree rules only.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    full()
