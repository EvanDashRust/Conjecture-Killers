"""Run python -B shared_far_depth_check.py. Pure standard library."""
from itertools import combinations,product
from random import Random

rng = Random(1331)


def power(n):
    return n>=4 and n&(n-1)==0


def images():
    S = 256
    prices = (1,4,8,16,32,64)
    def primary(x,c):
        return {x-1,x+1} if c==1 else {x+c,x-c+S}
    collisions = units = odd = 0
    for p,q,d in product(prices,prices,range(2,3*S)):
        if primary(0,p)&primary(d,q):
            total = p+q+d
            assert power(total) or (d%2 and power(total-2))
            collisions += 1
        if p==1 and S-1 in primary(d,q):
            total = p+q+d
            assert power(total) or (d==S and power(total-2))
            units += 1
        if q==1 and d+S-1 in primary(0,p):
            total = p+q+d
            assert power(total)
            units += 1
    for a,q,d in product(range(1,51,2),prices[1:],range(-2*S,2*S)):
        if a not in primary(d,q):
            continue
        assert d<0 and power(a+q-d) or (0<d<=a and d%2)
        odd += 1
    return collisions,units,odd


def zigzag():
    count = 0
    for _ in range(2000):
        n = rng.randint(2,40)
        # Unit progress on both rails at each plain step. Intervening
        # advances may be asymmetric and one track may be empty.
        levels = [[0],[0]]
        for j in range(n-1):
            for rail in range(2):
                levels[rail].append(levels[rail][-1]+1+rng.randrange(4))
        chosen = sorted(rng.sample(range(n),rng.randint(2,n)))
        lengths = {i:rng.choice((4,8,16,32)) for i in chosen}
        rail = 0
        path = [(rail,levels[rail][chosen[0]])]
        for j,i in enumerate(chosen):
            if j:
                path += [(rail,k) for k in range(path[-1][1]+1,levels[rail][i]+1)]
            path += [("rung",i,t) for t in range(1,lengths[i])]
            rail ^= 1
            path.append((rail,levels[rail][i]))
        assert len(path)==len(set(path))
        assert len(path)-1>=sum(lengths.values())
        count += 1
    return count


if __name__=="__main__":
    print("Image collisions in the three tests",images())
    print("Physical zigzags",zigzag())
