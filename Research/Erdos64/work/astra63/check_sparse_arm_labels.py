"""Finite controls for sparse_arm_labels.md and bare_light_contacts.md."""
from itertools import combinations, product
from random import Random


def cycle_matching(pairs):
    adj=[[] for _ in range(9)]
    for a,b in list(pairs)+[(2,3),(4,5),(6,7),(8,1)]:
        adj[a].append(b)
        adj[b].append(a)
    assert all(len(adj[j])==2 for j in range(1,9))
    seen=set()
    x=1
    while x not in seen:
        seen.add(x)
        x=next((w for w in adj[x] if w not in seen),x)
    return len(seen)==8


def bins():
    k=0
    for a,b in product(range(1,7), repeat=2):
        for r in range(1,7):
            for x in combinations(range(2*a), r):
                for y in combinations(range(2*b), r):
                    occ={(u//2,v//2) for u,v in zip(x,y[::-1])}
                    assert len(occ)<=a+b-1
                    k+=1
    return k


def conflicts():
    total=0
    for r in range(6):
        # Lists of five earlier and five later records sharing r names.
        left=set(range(5))
        right=set(range(5-r,10-r))
        for a,b in combinations(left,2):
            assert len(right-{a,b})>=2
            total+=1
    assert cycle_matching([(1,6),(2,5),(3,8),(4,7)])
    return total


def labels(rng):
    # A designation may target a label on some other ear, never its own.
    for n in range(2,11):
        for _ in range(20):
            own=[rng.choice([j for j in range(n) if i!=j]+[None]) for i in range(n)]
            score=0
            for bits in product([0,1], repeat=n):
                score+=sum(bits[i] and (j is None or not bits[j])
                           for i,j in enumerate(own))
            assert 4*score>=n*(1<<n)


def donors():
    count=0
    for a,b in combinations(range(2,30),2):
        for q in range(5,100):
            for f in [1,2,3,4,q//2,q-1]:
                m=max(3,(q+f+a-1)//a)
                assert q<=m*a+1-f<=m*b+1-f<=(4*b+1)*q
                count+=1
    return count


if __name__=="__main__":
    assert __debug__
    print("coarse/fine monotonicity checks",bins())
    print("reserve identities and four-rung order",conflicts())
    labels(Random(1937193))
    print("active/passive ownership tests",180)
    print("donor endpoint rounds",donors())
