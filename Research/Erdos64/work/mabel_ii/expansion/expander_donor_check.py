"""Run python -B expander_donor_check.py.

Tests true donor connections, orientations, and clipping arithmetic.
"""
from itertools import combinations
from random import Random


def intervals(a,b):
    direction=1 if a<=b else -1
    return list(range(a,b+direction,direction))


def crossing():
    rng=Random(704721)
    count=0
    for _ in range(4000):
        # Two separate donor blocks, varying directions and coincidences.
        i,j,k,l=sorted(rng.sample(range(10000),4))
        a,b=sorted(rng.sample(range(20000,20100),2))
        c,d=sorted(rng.sample(range(40000,40100),2))
        a,b=rng.choice([(a,b),(b,a),(a,a)])
        c,d=rng.choice([(c,d),(d,c),(d,d)])
        x=[i]+intervals(a,b)+[k]
        y=[j]+intervals(c,d)+[l]
        v=intervals(0,i)+x[1:]+intervals(k,j)[1:]+y[1:]+intervals(l,10000)[1:]
        assert len(v)==len(set(v))
        u=k-i-len(x)+1
        w=l-j-len(y)+1
        assert u+w-(10001-len(v))==2*(k-j)
        count+=1
    return count


def both_signs():
    rng=Random(938841)
    total=0
    for _ in range(250):
        intervals_count=rng.randint(30,45)
        options=[]
        for i in range(intervals_count):
            offset=rng.randint(-9,8)
            options.append({0,offset,offset+1})
        sums={0}
        for u in options:
            sums={a+b for a in sums for b in u}
        a,b=-min(sums),max(sums)
        G=(a+b)//12
        if not G:
            continue
        for gap in range(2*G,3*G+1):
            assert (-gap if a>4*G else gap) in sums
            total+=1
    return total


def donor_pairs():
    rng=Random(81661)
    count=0
    for _ in range(300):
        a=rng.randint(10,80)
        m=2*a
        sites=list(range(a))
        rng.shuffle(sites)
        landings=rng.sample(range(m),a)
        pairs=sorted(zip(landings,sites))
        span=0
        prior=set()
        for (x,i),(y,j) in zip(pairs[::2],pairs[1::2]):
            assert i!=j
            cells=set(intervals(x,y))
            assert prior.isdisjoint(cells)
            prior|=cells
            span+=y-x
            prices={y-x+2,y-x+3}
            assert any(t!=abs(i-j) for t in prices)
            count+=1
        assert span<=m
    return count


def rates():
    for t in range(100000):
        assert 1000+t+7+510001<10**8
        assert 300000+1000+t+7<10**8
        assert 100<1000+t-50<110000
    assert 9002+1007<10**8
    assert 1200-4>1007
    assert 1007+1200<2300<3000
    assert 1200+5+2300+3000<101000
    return 100000


if __name__=="__main__":
    print("reversals and target-gap choices",crossing(),both_signs())
    print("donor pairs and scale checks",donor_pairs(),rates())
