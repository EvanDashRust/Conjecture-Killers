"""Check the short openings, projected colors and spliced long arms in occupied_hubs."""
from itertools import product,combinations


def openings():
    tests=0
    # Interval endpoints see a,b or an S site. Allocate private S sites
    # first. Repeated S only turns the surviving opening into a cycle.
    for labels in product('abS', repeat=8):
        price={}
        for j in range(0,8,2):
            u,v=sorted(labels[j:j+2])
            if u==v:
                price['opening']=4
            if (u,v) in price:
                price['opening']=8
            price[u,v]=4
        assert price.get('opening') in (4,8)
        tests+=1
    print('bridge endpoint words',tests)
    choices=['ab','aS','bS','SS']
    for sides in product(choices,repeat=4):
        assert 'SS' in sides or len(set(sides))<len(sides)
    print('tree leaf words',len(choices)**4)


def colors():
    tested=miss=0
    for n in range(3,13):
        if n in (4,8):continue
        pairs=[(a,b) for a,b in combinations(range(n),2)
               if 1<=abs(n-2*(b-a))<=2]
        for ids in product([1,2,3],repeat=n):
            if 1 not in ids and 3 not in ids:continue
            if 2 not in ids and 3 not in ids:continue
            tested+=1
            if not any(ids[i]|ids[j]==3 for i,j in pairs):
                miss+=1
                assert n%4==2
                assert all(x in (1,2) for x in ids)
                assert all(ids[i]!=ids[(i+1)%n] for i in range(n))
                v=ids.index(2)
                assert ids[(v+2)%n]==2
    print('cycle colorings',tested,'parity exceptions',miss)

def splice():
    count=0
    for prefix in range(5,65):
        x=prefix
        for t in range(1,x+1):
            for branch in range(1,6):
                # 0 is the physical packing tip a.
                line=list(range(0,x+1))
                stop=list(range(-branch,0))+[t]
                # A different block projection z must be retained along
                # with its own approach. 101 is an internal example site.
                z=100
                leg=[x,101,z,0]
                edges={frozenset((a,b)) for seq in (line,stop,leg)
                        for a,b in zip(seq,seq[1:])}
                if 2*t>=x:
                    trial=stop+line[:t][::-1]
                else:
                    trial=stop+line[t+1:]+leg[1:]
                assert all(frozenset(e) in edges for e in zip(trial,trial[1:]))
                assert trial[0]==-branch and trial[-1]==0
                assert len(set(trial))==len(trial) and 2*(len(trial)-1)>=x
                count+=1
    print('first hits including shared entry',count)


def two_rungs():
    # The cheapest two same-side tests use a link with one edge.
    # Their summed cost is independent of both first-hit positions.
    count=0
    for d in range(4,36):
        for e in range(d,2*d+1):
            for a,b in product(range(1,d),range(1,e)):
                p,q=a+b+1,(d-a)+(e-b)+1
                assert p+q==d+e+2 and max(p,q)>d
                count+=1
    print('cross-class interior joins',count)


if __name__=='__main__':
    openings()
    colors()
    splice()
    two_rungs()
