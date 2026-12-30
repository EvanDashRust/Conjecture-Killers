"""Complementary parity and occurrence-word tests."""
from itertools import combinations
from random import Random
from collections import Counter
from check_even_payment import adj, penalty, even_sets, comps


def complement_tests(rng):
    checked=savings=detached=0
    for trial in range(600):
        n=rng.randrange(5,10)
        graph=set(rng.sample(list(combinations(range(n),2)),
                             rng.randrange(n+1,min(n+5,n*(n-1)//2)+1)))
        all_even=list(even_sets(graph))
        for _ in range(5):
            H=set(rng.sample(range(n),rng.randrange(1,n)))
            F,A=rng.choice(all_even)
            for B,M in all_even:
                if not B-F:
                    continue
                new=adj(B-F)
                if any(len(N)>1 for z,N in new.items() if z in A and z not in H):
                    continue
                if any(len(N)!=2 for z,N in new.items() if z not in A and z not in H):
                    continue
                if not all(K&H for K in comps(new)):
                    continue
                C=F^B
                L=adj(C)
                assert all(len(N)%2==0 for N in L.values())
                p,q,r=penalty(A,H),penalty(M,H),penalty(L,H)
                assert q+r<=p
                assert len(B)+len(C)==len(F)+2*len(B-F)
                checked+=1
                savings+=int(q+r<p)
                detached+=sum(not (K&H) for J in (M,L) for K in comps(J))
    print("complementary pairs, strict penalty savings, H-free components",
          checked,savings,detached)
    assert checked*savings*detached


def edge(x,y):
    return min(x,y),max(x,y)


def circuit_test(rng):
    accepted=rejected=split=repeated=strict=0
    for trial in range(4000):
        H=set()
        tours=[]
        old=set()
        n=0
        for i in range(rng.randint(1,5)):
            root=n
            n+=1
            if rng.random()<.65:
                H.add(root)
            tour=[root]
            for _ in range(rng.randint(1,4)):
                length=rng.randrange(3,10)
                tour += list(range(n,n+length-1))+[root]
                n+=length-1
            old.update(edge(x,y) for x,y in zip(tour,tour[1:]))
            tours.append(tour)
        formal=[]
        removable=[]
        for t in tours:
            start=len(formal)
            formal+=t
            candidates=[j for j in range(1,len(t)-2) if t[j]!=t[0] and
                        t[j+1]!=t[0]]
            rng.shuffle(candidates)
            for j in candidates[:4]:
                if all(abs(j+start-v)>1 for v in removable):
                    removable.append(j+start)
        if not removable:
            continue
        pairs=rng.sample(removable,rng.randint(1,len(removable)))
        tips=[u for v in pairs for u in (v,v+1)]
        rng.shuffle(tips)
        links=list(zip(tips[::2],tips[1::2]))
        # Keep every formal seam. Replace selected one-edge gaps by private ears.
        arcs=[(i-1 if i else len(formal)-1,i) for i in range(len(formal))]
        arcs=[e for e in arcs if e[0] not in pairs]+links
        degree=Counter(i for e in arcs for i in e)
        assert set(degree)==set(range(len(formal))) and set(degree.values())=={2}
        reached={0}
        while True:
            prev=len(reached)
            for x,y in arcs:
                if x in reached or y in reached:
                    reached.update((x,y))
            if len(reached)==prev:
                break
        if len(reached)<len(formal):
            rejected+=1
            continue
        kept=old-{edge(formal[i],formal[i+1]) for i in pairs}
        for x,y in links:
            kept.update((edge(formal[x],n),edge(formal[y],n)))
            n+=1
        G,J=adj(old),adj(kept)
        assert all(len(N)%2==0 for N in J.values())
        assert all(len(J[v])<=len(G[v]) for v in G)
        assert penalty(J,H)<=penalty(G,H)
        accepted+=1
        repeated+=int(any(len(N)>2 for N in G.values()))
        split+=int(len(tours)>1)
        strict+=int(penalty(J,H)<penalty(G,H))
    print("single rethreadings, multiple components, repeated sites, strict savings",
          accepted,split,repeated,strict)
    print("rejected disconnected words",rejected)
    assert accepted*repeated*split*strict


if __name__=="__main__":
    rng=Random(202612300645)
    complement_tests(rng)
    circuit_test(rng)
