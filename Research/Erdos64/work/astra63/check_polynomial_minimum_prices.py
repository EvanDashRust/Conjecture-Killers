"""Finite controls for half_density_minima and polynomial_minimum_prices."""
from random import Random

def gaps(s):
    ordered=sorted(s)
    return max([0]+[y-x for x,y in zip(ordered,ordered[1:])])


def run_counts():
    cases=0
    for mask in range(1,1<<15):
        X={i+2 for i in range(15) if mask>>i&1}
        K=max(3,gaps(X),2*(min(X)-1))
        for j in (1,2):
            new={i+j for i in X}-X
            chains=[]
            for last in new:
                first=last-j
                while first-j in X:
                    first-=j
                chains.append((first,last-j))
            assert sum((b-a)//j+1 for a,b in chains)==len(X)
            assert max(X)<=2*len(X)+K*(len(chains)+1)+1
            # Check both translates explicitly.
            assert len(X | {x+j for x in X})-len(X)==len(chains)
            cases+=1
    return cases


def corridor():
    rng=Random(7301)
    trials=0
    for K in range(3,42):
        for _ in range(30):
            base=0
            costs={rng.randint(1,6)}
            costs.add(min(costs)+1)
            thin=0
            while thin<K:
                if rng.randrange(2):
                    base+=2
                else:
                    b=rng.randint(1,9)
                    step=rng.randint(1,2)
                    costs={u+a for u in costs for a in [b,b+step]}
                    thin+=1
            assert max(costs)-min(costs)>=K and gaps(costs)==1
            X=[rng.randrange(1,K//2+1)]
            for _ in range(12):
                X.append(X[-1]+rng.randint(1,K))
            A={x+base+y for x in X for y in costs}
            assert gaps(A)==1
            assert min(A)==min(X)+base+min(costs)
            assert max(A)==max(X)+base+max(costs)
            trials+=1
    return trials


def power(x):
    return x>=4 and not x&(x-1)


def plain():
    # Count every list of seven tiny caps passing the two-position tests.
    # Dyadic alternatives include options of a nonbare support.
    states=((1,),(4,5),(3,4),(7,8),(8,9),(15,16),(16,17))
    counts=[0]*8
    def grow(L):
        counts[len(L)]+=1
        if len(L)==7:
            return
        for R in states:
            i=len(L)
            if not any(power(x+y+2*(i-j)) for j,Q in enumerate(L) for x in R for y in Q):
                if L:
                    assert not (R==(1,)==L[-1])
                grow(L+[R])
    grow([])
    return counts


def power_budget():
    # Reflection estimate with epsilon=t^(-2/3) and t=b^9.
    for b in [2,3,4,9,11,37,51,100,1000]:
        t=b**9
        assert (t//b**3)*b**2==b**8
        assert (t*(t//(b*b)))==(b**8)**2
        assert b**6<=b**8
    # With H=K^11 the proportion K/H^(1/9) tends to zero.
    for K in (4,5,8,10,60,129,200,220,65537):
        H=K**11
        assert K**9 * K**2 == H
        assert K*H*K==K**13


if __name__=="__main__":
    print("step run checks",run_counts())
    print("adjustable closing intervals",corridor())
    print("plain chain totals",plain())
    power_budget()
    print("power bookkeeping passed")
