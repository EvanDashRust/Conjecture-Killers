"""Finite controls for stem_leaf_count.md. Labels A,B are on the packing.
Labels c,d are off it. These are abstract weighted trees, not host models.
"""
from functools import lru_cache
from itertools import product, combinations
from collections import Counter


@lru_cache(None)
def trees(n):
    if n==1:
        return ((),)
    out=[]
    def build(start,remaining,items):
        if remaining==0:
            if len(items)>=2:
                out.append(tuple(items))
            return
        for k in range(start,min(remaining,n-1)+1):
            for big in trees(k):
                if items and leaves(items[-1])==k and items[-1]>big:
                    continue
                build(k,remaining-k,items+[big])
    build(1,n,[])
    return tuple(out)


def leaves(T):
    return sum(map(leaves,T)) if T else 1


def structure(T):
    words=[]
    nodes=[]
    def rec(t,w):
        if not t:
            words.append(w)
            return [len(words)-1]
        children=[rec(branch,w+(i,)) for i,branch in enumerate(t)]
        nodes.append(children)
        return [i for child in children for i in child]
    rec(T,())
    return words,nodes


def lca(a,b):
    for n,(x,y) in enumerate(zip(a,b)):
        if x!=y:
            return n
    raise AssertionError("distinct leaves expected")


def legal(colors,words,nodes,costs):
    depths=[len(w)+q for w,q in zip(words,costs)]
    for i,j in combinations(range(len(colors)),2):
        if colors[i]!=colors[j]:
            continue
        if depths[i]!=depths[j]:
            return False
        for k,d in enumerate(colors):
            if d==colors[i] or (colors[i].isupper() and d.islower()):
                continue
            if lca(words[i],words[k])!=lca(words[j],words[k]):
                return False
    for branches in nodes:
        sizes=Counter()
        tracks=Counter()
        for b in branches:
            names={colors[i] for i in b}
            if len(names)==1:
                d=next(iter(names))
                sizes[d]+=len(b)
                tracks[d]+=1
        if any(tracks[d]>=2 and sizes[d]>=3 for d in sizes):
            return False
    return True


def check(max_n):
    tried=good=0
    maxima=[0,0]
    unrestricted=False
    for n in range(2,max_n+1):
        for T in trees(n):
            words,nodes=structure(T)
            for tags in product("ABcd",repeat=n):
                # Ignore the swap between labels of the same type.
                if "B" in tags and ("A" not in tags or tags.index("B")<tags.index("A")): continue
                if "d" in tags and ("c" not in tags or tags.index("d")<tags.index("c")): continue
                terms=product((1,2),repeat=n) if n<=4 else ((1,)*n,)
                for costs in terms:
                    tried+=1
                    if not legal(tags,words,nodes,costs):
                        continue
                    good+=1
                    maxoff=max(tags.count(x) for x in "cd")
                    maxon=max(tags.count(x) for x in "AB")
                    assert maxoff<=2
                    # E=1, U=0 gives H*=4 in this test.
                    assert maxon<=8*4
                    maxima[0]=max(maxima[0],maxoff)
                    maxima[1]=max(maxima[1],maxon)
                    if maxon>2:
                        unrestricted=True
    assert unrestricted
    print("abstract trees and assignments",tried,"admitted",good,
          "largest off/on multiplicities",maxima)


def unequal_control():
    # Two binary cherries, each with one on-A occurrence. One side carries
    # c, the other d. The two on-A-to-c distances are 5 and 7.
    words,nodes=structure((((),()),((),())))
    tags="AcAd"
    costs=(1,2,1,2)
    assert legal(tags,words,nodes,costs)
    dist=lambda i,j: len(words[i])+len(words[j])+costs[i]+costs[j]-2*lca(words[i],words[j])
    assert dist(0,1)!=dist(2,1)
    print("on-A to off-A distances need not agree",dist(0,1),dist(2,1))


if __name__=="__main__":
    assert __debug__
    check(7)
    unequal_control()
