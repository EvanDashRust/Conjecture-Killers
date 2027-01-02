"""Two deletions in sparse coordinates, including near-flat monotone links."""
from collections import Counter
from itertools import combinations
from random import Random


def run(rng, cnt):
    r = rng.randint(1, 15)
    f = rng.randint(2, 6)
    R = f*r
    nbin = rng.randrange(4, 10)
    bin_size = 10**7 * R
    # Each bin has one nontrivial reversed list to a far bin. The simulation
    # uses disjoint pairs, including ties at landing sites.
    pairs = [(i, nbin-1-i) for i in range(nbin//2)]
    centers = {b*bin_size+w for b in range(nbin) for w in [0,bin_size-1]}
    channels = []
    for a,b in pairs:
        x,y = (a*bin_size + 10**4*R,b*bin_size + 9*10**6*R)
        links = []
        for _ in range(rng.randrange(3,75)):
            x += rng.choice([0,rng.randrange(R+1),rng.randrange(3000*R)+1])
            y -= rng.choice([0,rng.randrange(R+1),rng.randrange(3000*R)+1])
            links.append((x,y))
        for reverse in [False,True]:
            z = [(u,v) if not reverse else (v,u) for u,v in links]
            witness = [(min(i,j),max(i,j)) for (i,u),(j,v) in combinations(z,2)
                       if abs(i-j)>20*R and u!=v]
            def cover(q):
                if not q:
                    return
                a = min(i for i,v in q)
                if max(i for i,v in q) - a <= 40*R:
                    centers.add(a)
                else:
                    assert len({v for i,v in q}) == 1
                    centers.add(q[0][1])
            if not witness:
                cover(z)
            else:
                lo,hi = min(v for u,v in witness),max(u for u,v in witness)
                centers.update([lo,hi])
                cover([(i,v) for i,v in z if i<lo])
                cover([(i,v) for i,v in z if i>hi])
        channels.append(links)
    for links in channels:
        active = [(x,y) for x,y in links if all(min(abs(x-c),abs(y-c))>500*R for c in centers)]
        if not active:
            cnt['empty'] += 1
            continue
        cnt['active channels'] += 1
        rng.shuffle(active)
        anchors = []
        for x,y in active:
            if all(min(abs(x-i),abs(y-j))>20*R for i,j in anchors):
                anchors.append((x,y))
        anchors.sort()
        assert all(u<v and i>j for (u,i),(v,j) in zip(anchors,anchors[1:]))
        for x,y in active:
            rx = sum(i<x for i,j in anchors)
            ry = sum(j>y for i,j in anchors)
            assert abs(rx-ry) <= 3
            assert any(min(abs(x-i),abs(y-j))<=20*R for i,j in anchors)
            cnt['cleared'] += 1
        cnt['anchors'] += len(anchors)
    # Arithmetic after two upper bounds, with a deliberately loose absolute factor.
    K,b = rng.randint(1,500), rng.randint(1,500)
    count1 = (20*nbin**2+1)*(1000*R+1)
    limit = (12*r+2)*K*(b+count1)
    count2 = count1 + 2*limit*(40*R+1)
    m = count2 + (R+1)*K*(b+count2)
    assert m <= 10**10*K*K*r**4*f**3*(b+nbin**2)


if __name__ == '__main__':
    rng=Random(641002)
    cnt=Counter()
    for _ in range(400):
        run(rng,cnt)
    print("Synthetic ordered lists, both witness directions, separated ranks and second deletions")
    print(sorted(cnt.items()))
