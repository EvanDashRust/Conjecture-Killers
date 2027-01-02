"""Constructive search on cycles with private subdivided arms. No minimality input."""
from itertools import combinations
from random import Random

from hub_repair import Hub,power


def fixture(n,prices):
    assert len(prices)==n-1
    data=dict(n=n,q=0,edges=[[i,(i+1)%n] for i in range(n)],
              direct=[v+1 for v,t in enumerate(prices) if t==1],arms=[])
    for v,t in enumerate(prices,1):
        if t>1:
            p=[0,*range(2,t+1),1]
            data["arms"].append(dict(gate=v,n=t+1,edges=[list(e) for e in zip(p,p[1:])]))
    return data


def try_list(n,prices):
    return all(not any(power(prices[i]+prices[j]+b) for b in (j-i,n+i-j))
               for i,j in combinations(range(len(prices)),2))


def search(n,need,cap,rounds,seed=985):
    rng=Random(seed)
    checked=0
    for _ in range(rounds):
        order=list(range(n-1))
        rng.shuffle(order)
        values=[0]*(n-1)
        direct_goal=rng.randint(0,n-1-need)
        for pos in order:
            choices=list(range(2,cap+1))
            rng.shuffle(choices)
            if values.count(1)<direct_goal:
                choices.insert(0,1)
            for t in choices:
                if all(not u or all(not power(t+u+r)
                        for r in (abs(pos-i),n-abs(pos-i))) for i,u in enumerate(values)):
                    values[pos]=t
                    break
            if not values[pos]:
                break
        if not all(values):
            continue
        assert try_list(n,values)
        checked+=1
        hub=Hub(fixture(n,values),control=True)
        last=list(hub.search())[-1]
        if not last["safe"]:
            return values,checked
    return None,checked


if __name__=="__main__":
    for n in [5,6,7,9,10]:
        print(n,search(n,min(6,n-2),18,100))
