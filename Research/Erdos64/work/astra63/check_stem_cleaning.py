"""Check the component deletion rule in stem_cleaning.md.
Witnesses are abstract connected record sets in these controls. No growth
or path existence follows from the simulation.
"""
from itertools import combinations
from random import Random


def check(labels,scale,candidates):
    n=len(labels)
    neighbors=[{j for j in range(n) if labels[i]&labels[j]} for i in range(n)]
    def component(i):
        reached=set([i])
        stack=[i]
        while stack:
            e=stack.pop()
            for y in neighbors[e]-reached:
                stack.append(y);reached.add(y)
        return frozenset(reached)
    components=list(map(component,range(n)))
    active=set(range(n))
    paid=set()
    bad=0
    good=0
    for D in sorted(set(scale)):
        maximal=[]
        points=set()
        for i,w in candidates:
            if scale[i]!=D or not w<=active:
                continue
            assert i in w and w<=components[i] and max(scale[j] for j in w)<=D
            cover=set.union(*(labels[j] for j in w))
            if not cover&points:
                points|=cover
                maximal.append((i,w))
        for i,w in maximal:
            cluster=components[i]
            future={j for j in cluster if scale[j]>=D}
            if len(future)<=2:
                good+=len(future&active)
                active-=future
                paid.add(cluster)
            else:
                bad+=1
                touched=set.union(*(neighbors[j] for j in w))
                active-={j for j in touched if scale[j]<=D}
        assert all(not w<=active for i,w in candidates if scale[i]<=D)
    assert good<=2*len(paid)<=2*len(set.union(*labels))
    return len(active),bad,good


def test(seed):
    rng=Random(seed)
    n=rng.randrange(5,26)
    labels=[set(rng.sample(range(1+n//2),rng.randrange(1,4))) for i in range(n)]
    scale=[rng.randint(1,6) for i in range(n)]
    candidates=[]
    for i in range(n):
        for _ in range(rng.randrange(4)):
            support={i}
            for step in range(rng.randrange(6)):
                vertices=set.union(*(labels[j] for j in support))
                choices=[j for j in range(n) if labels[j]&vertices and scale[j]<=scale[i]]
                support.add(rng.choice(choices))
            candidates.append((i,support))
    rng.shuffle(candidates)
    return check(labels,scale,candidates)


if __name__=="__main__":
    assert __debug__
    tests=[test(i) for i in range(500)]
    print("synthetic sweeps",len(tests),"retained, poor witnesses, good deletions",
          tuple(map(sum,zip(*tests))))
    for n in (20,200):
        testcase=check([{0} for _ in range(n)],[1]*(n-1)+[2],[(n-1,{0,n-1})])
        assert testcase==(n-1,0,1)
        print("shared color with",n-1,"earlier owners costs",testcase[2],"good deletion")
