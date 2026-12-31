"""Finite common-step and parity tests for ladder_station_modulus.md.

Run with Python 3. Weighted links represent fresh private paths. No shared
label identity is assumed between two prices on one physical alternative.
"""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random

C = Counter()
rng = Random(915516)


def sums(a):
    out = 1
    for v in a:
        out |= out << v
    return out


def reductions():
    for Q in range(2,11):
        for m in range(1,Q+1):
            for G in combinations(range(1,Q+1),m):
                d = gcd(*G)
                outputs = sums([x for x in G for _ in range((2 if x==1 else 1)*Q*Q)])
                start, stop = (Q*Q+d-1)//d*d, (2*Q*Q)//d*d
                assert all((outputs>>i)&1 for i in range(start,stop+1,d))
                for j in range(6):
                    a = d*rng.randrange(1,1+Q//d)
                    outputs |= outputs << a
                    stop += a
                    assert all((outputs>>i)&1 for i in range(start,stop+1,d))
                C['frequent positive menu and absorption'] += 1


def nesting():
    for _ in range(600):
        q = rng.randrange(4,40)
        slots = 2**rng.randrange(2,8)
        depth = slots.bit_length()-1
        threshold = rng.randrange(1,6)
        values = [Counter(rng.choices(range(1,q+1),k=rng.randrange(9))) for i in range(slots)]
        rows = []
        while values:
            rows.append([gcd(*(v for v in row if row[v]>=threshold)) for row in values])
            if len(values)==1:
                break
            values=[values[j]+values[j+1] for j in range(0,len(values),2)]
        for start in range(slots):
            path = [row[start>>k] for k,row in enumerate(rows)]
            assert all(not x or (y and x%y==0) for x,y in zip(path,path[1:]))
            assert sum(x!=y for x,y in zip(path,path[1:])) <= q.bit_length()
            C['monotone parent gcd along a chain'] += 1
        assert len(rows)==depth+1


def target_cells():
    for d in range(2,80):
        M=1<<(d.bit_length()*2+7)
        for j,k in ((2,11),(11,20),(2,20)):
            target = (8 if k-j==9 else 16)*M
            gap = (k-j-1)*M+1
            a = d*((d*d+d-1)//d)
            b = d*(M//(3*d))
            cells = k-j-1
            for L,R in product((M//4,M//3,M//2,2*M//3,3*M//4-2*d),repeat=2):
                R += (target-(R+L+gap))%d
                if R>3*M//4:
                    continue
                need = L+R+gap-target
                assert -((j+1)*M-1-R)+(k*M+L) == L+R+gap
                assert need%d==0 and cells*a <= need <= cells*b
                totals = [a]*cells
                left = need-cells*a
                for i in range(cells):
                    up = min(b-a,left)
                    totals[i] += up
                    left -= up
                assert not left and all(t%d==0 for t in totals)
                assert gap+L+R-sum(totals)==target
                C['cap and rounded payment coordinates'] += 1

def ladder(d, flip, extra, trials):
    # Each triple uses two of its three rungs. The first gaps within a
    # triple need not be balanced. This checks the alternate mask proof.
    turns = d//gcd(d,2)
    triples, l, r = [], [], []
    left,right=0,90000
    for i in range(turns):
        base = len(l)
        for k in range(3):
            left += 1 if k==2 else rng.randint(1,3)
            right -= 1 if k==2 else rng.randint(1,3)
            l.append(left)
            r.append(right)
        triples.append((base,base+1,base+2))
    l += [left+4,left+9]
    r += [right-3,right-7]
    prices = [d*rng.randint(1,5)+(v-u)%d for u,v in zip(l,r)]
    last = len(l)-1
    # Compress all intervals into single weighted links at all endpoints.
    coords = sorted(l+r+[0,90000])
    pos = {x:i for i,x in enumerate(coords)}
    def traverse(mode,mask):
        X,Y = (l,r) if not flip else (r,l)
        if mode: X,Y = Y,X
        start = 0 if X is l else 90000
        route = []
        for i,(a,b,c) in enumerate(triples):
            route.extend((a,c if (mask>>i)&1 else b))
        if mode: route.append(last-1)
        tip = X[last] if not mode else Y[last]
        used = {start}
        price = 0
        current = start
        for a in route+[None]:
            j = X[a] if a is not None else tip
            g,h = pos[current],pos[j]
            step = (1 if h>g else -1)
            trail = [coords[k] for k in range(g+step,h+step,step)]
            assert not used.intersection(trail)
            used.update(trail)
            price += abs(current-j)
            if a is not None:
                current = Y[a]
                assert current not in used
                used.add(current)
                X,Y = Y,X
                price += prices[a]
        assert tip == (r[last] if flip else l[last])
        price += extra
        return start+price if start==0 else start-price

    seen = [set(),set()]
    for mode in (0,1):
        base = traverse(mode,0)
        for m in range(turns+1):
            val=traverse(mode,(1<<m)-1)
            seen[mode].add(val%d)
        assert len(seen[mode])==turns
        for mask in trials:
            val=traverse(mode,mask)
            sign= -1 if flip==mode else 1
            assert (val-base-sign*2*mask.bit_count())%d==0
            C['actual nested detour choices'] += 1
    assert seen[0]==seen[1]
    C['complete common parity masks'] += 1


if __name__=='__main__':
    reductions()
    nesting()
    target_cells()
    for d in range(2,34):
        turns = d//gcd(d,2)
        trials = list(range(1<<turns)) if turns<=9 else [rng.randrange(1<<turns) for _ in range(60)]
        for flip in (0,1):
            for extra in (2,5,32):
                ladder(d,flip,extra,trials)
    # Negative control. Changing a two-step gap can leave a proper
    # subgroup untouched even if all rung residues are admissible.
    assert len({(4*k)%12 for k in range(12)}) < 12//2
    C['nonunit-step obstruction retained'] += 1
    print('Uniform station and nested parity controls')
    for k,v in sorted(C.items()):
        print(f'{k}  {v}')
    print('All assertions passed')
