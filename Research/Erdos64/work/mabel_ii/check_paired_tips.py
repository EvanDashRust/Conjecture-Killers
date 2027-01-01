"""Joint tip transfer with intersections, followed by actual cycle checks."""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


rng=Random(314715926)
cnt=Counter()


def transfer(graph,free,ends,old):
    k=6
    f=3
    r=1+2*f+3*k+1
    rooms=[]
    free=list(sorted(free))
    rng.shuffle(free)
    while len(rooms)<r:
        a,b,c=[free.pop() for _ in range(3)]
        nx.add_path(graph,[a,b,c])
        rooms.append({a,b,c})
    together=set.union(*rooms)
    # For each candidate, some other locations will fail its half test.
    miss=[set(rng.sample(range(r),rng.randrange(1,f+1))) for _ in range(r)]
    def sides(begin,other):
        assert begin in old[other^1]
        return set(old[other^1])-{begin}
    # Construct the disjoint family from the second contact. Paths may
    # pass through other candidates. Reserve one distinct possible endpoint
    # in each room; allow all other candidates as transit sites.
    last=[rng.choice(sorted(s)) for s in rooms]
    supply=list(sorted(together-set(last)))+free[:r]
    rng.shuffle(supply)
    paths=[]
    used=set()
    for j in range(r):
        trail=[ends[1]]
        local=sides(ends[1],0)
        if local and rng.randrange(2):
            trail.append(rng.choice(sorted(local)))
        for _ in range(rng.randrange(3)):
            for a in supply:
                if a not in rooms[j] and a not in used:
                    trail.append(a)
                    used.add(a)
                    break
        trail.append(last[j])
        nx.add_path(graph,trail)
        paths.append(trail)
    outside=[set(p)-old[1] for p in paths]
    assert sum(map(len,outside))==len(set.union(*outside))
    assailed=set.union(*outside)|together
    left=[]
    for i in range(r):
        v=sorted(assailed-rooms[i])
        local=sides(ends[0],1)
        trail=[ends[0]]
        if local and rng.randrange(2):
            trail.append(rng.choice(sorted(local)))
        trail.extend(rng.sample(v,rng.randrange(4)))
        trail.append(rng.choice(sorted(rooms[i])))
        nx.add_path(graph,trail)
        left.append(trail)
    assert all(len(p)<=k and set(p).isdisjoint(old[side^1]) and
               set(p)&rooms[i]=={p[-1]} and nx.is_simple_path(graph,p)
               for side,family in enumerate([left,paths]) for i,p in enumerate(family))
    good=[]
    for i,l in enumerate(left):
        hits=0
        for j,rgt in enumerate(paths):
            clash=not set(l).isdisjoint(rgt)
            hits+=clash
            cross=not (rooms[i].isdisjoint(rgt) and rooms[j].isdisjoint(l))
            lost=i in miss[j] or j in miss[i]
            if i!=j:
                cnt["intersections"]+=clash
                cnt["crossed ends"]+=cross
                cnt["certificate losses"]+=lost
            if i==j or clash or cross or lost:
                continue
            good.append((i,j))
        assert hits<=k
    assert len(good)>=r*(r-1-2*f-3*k)
    i,j=rng.choice(good)
    cnt["all ordered choices"]+=r*r
    cnt["valid transfers"]+=len(good)
    cnt["steps taken"]+=1
    return (left[i],paths[j]), (rooms[i],rooms[j])


def full_cycles():
    for _ in range(44):
        g=nx.Graph()
        # An actual section having five independent +1 choices. The
        # alternative interiors must survive all paired transfers.
        fixed=list(range(6))
        options=list(range(6,11))
        nx.add_path(g,fixed)
        for i,z in enumerate(options):
            nx.add_path(g,[i,z,i+1])
        old=({0,11,12},{5,13,14})
        for v in old:
            nx.add_path(g,sorted(v))
        trails=[[0],[5]]
        seen=set(fixed+options)
        for j in range(rng.randint(12,36)):
            fresh=set(range(100+150*j,250+150*j))
            # Discarded candidate and released buffer sites may be reused.
            fresh|=set(g)-seen-old[0]-old[1]
            batch,room=transfer(g,fresh,[t[-1] for t in trails],old)
            assert not room[0]&room[1]
            for i in (0,1):
                t=trails[i]
                a=batch[i]
                assert t[-1]==a[0]
                assert not seen&set(a[1:])
                t.extend(a[1:])
                seen.update(a[1:])
                assert seen&room[i]=={t[-1]}
            old=room
        g.add_edge(trails[0][-1],trails[1][-1])
        lengths=set()
        for size in range(6):
            for use in combinations(range(5),size):
                route=[]
                for i in range(5):
                    route.append(i)
                    if i in use:
                        route.append(options[i])
                route.extend(trails[1])
                route.extend(reversed(trails[0][1:]))
                assert nx.is_simple_path(g,route)
                assert g.has_edge(route[-1],route[0])
                assert len(route)==len(trails[0])+len(trails[1])+4+size
                lengths.add(len(route))
                cnt["literal cycles"]+=1
        assert len(lengths)==6 and max(lengths)-min(lengths)==5


def concentration_failure():
    # A rank guarantee from either contact alone is insufficient.
    # Both families cross one internal vertex unless extra protection
    # is available. The conclusion of the sampling step must fail.
    r=20
    for i in range(r):
        for j in range(r):
            assert not {0,2,3+i}.isdisjoint({1,2,3+j})
            cnt["negative control"]+=1


if __name__=="__main__":
    full_cycles()
    concentration_failure()
    for x,y in sorted(cnt.items()):
        print(x,y)
