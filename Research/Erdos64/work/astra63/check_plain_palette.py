"""Finite recurrence and number-set tests for plain_palette.md."""
from itertools import product
from math import ceil, sqrt, log2


def counts():
    D = [0,0]
    for q in range(2,81):
        D.append(D[-1] + 2**(q-2)*(D[-2]+1))
        T = 0
        for k in range(2,q+1):
            T = 2*T+1+D[q-k]
        assert T == D[q]
        assert D[q] == sum(2**a * (D[a]+1) for a in range(q-1))
        assert 1+D[q] <= 2**(q*q//4+q)
        if q<=18:
            total = sum(1 << sum(i for i in range(q-1) if mask >> i & 1)
                        for mask in range(1<<(q-1)) if not (mask & (mask<<1)))
            assert total == 1+D[q]
    assert D[2:8] == [1,3,11,43,235,1643]
    print("Palette recurrence through q=80 and subset check through q=18",D[2:10])


def check_tree(h):
    W = 1 << (64*h-1).bit_length()
    q = h.bit_length()+1
    powers = [8*W << i for i in range(q+2)]
    labels = {}
    requests = {}
    totals = [0,0]
    for i in range(h+1):
        for v in range(2**i,2**(i+1)):
            banned = []
            for r in range(1,i//2+1):
                if (v >> (r-1)) & ((1 << r)-1) == 1:
                    u = v >> (2*r)
                    b = (v >> (2*r-1)) & 1
                    banned.append(labels[u][b])
            assert len(banned) <= h.bit_length()-1
            labels[v] = sorted(set(range(q))-set(banned))[:2 if i<h else 1]
            for b,col in enumerate(labels[v]):
                leaf = ((v*2+b) << (h-i-1)) if i<h else v
                val = powers[col]-2*(h-i)
                requests.setdefault(leaf,set()).add(val)
            leaf = v << (h-i)
            requests.setdefault(leaf,set()).add(powers[q+i%2]-1-2*(h-i))
    for i in range(h-1,-1,-1):
        for v in range(2**i,2**(i+1)):
            a,b = (requests.pop(2*v+j) for j in (0,1))
            for x,y in product(a,b):
                z = x+y+4
                assert z&(z-1)
                totals[0] += 1
            assert powers[labels[v][0]]-2 in a
            assert powers[labels[v][1]]-2 in b
            c = {x+2 for x in a|b}
            assert powers[q+i%2]-1 in c
            for x in c:
                assert x % W <= 2*h or x % W >= W-2*h-1
                totals[1] += 1
            requests[v] = c
    # Bounds for all pairs involving any modular entry at a pure split.
    assert W//4-2*h-1 > 0
    assert 3*W//4 + 4*h < W
    return totals


def adaptive(h):
    q = ceil(sqrt(24*(log2(h)+4)))+3
    W = 1 << (64*h-1).bit_length()
    T = 500*h
    powers = [1 << ((64*(W+T)-1).bit_length()+j) for j in range(q+2)]
    costs = {}
    n = 0
    pairs = 0
    high = 0
    # A path records the labels chosen on its previous edges.
    def go(path, word):
        nonlocal n,pairs,high
        n += 1
        i = len(path)
        right = [j+1 for j,bit in enumerate(path) if bit]
        signals = [(s-2, b, 2*b-s, word[s-2])
                   for s,b in zip(right,right[1:]) if s>=2]
        stress = {}
        for x,b,t,c in signals:
            for u in range(x,min(t,i)+1):
                stress.setdefault(u,[0]*q)[c]+=1
        if stress:
            assert max(map(sum,stress.values())) <= log2(h)+4
            k = max(sum(a > 0 for a in v) for v in stress.values())
            assert k*k <= 24*(log2(h)+4)
            high = max(k,high)
        ban = {c for x,b,t,c in signals if t==i}
        if i>=2 and not path[-1]:
            ban.add(word[-2])
        weights = [0]*q
        for x,b,t,c in signals:
            if t>i: weights[c]+=1
        choices=sorted(set(range(q))-ban,key=lambda c: (-weights[c],c))
        assert len(choices)>=2
        for bit in range(2 if i<h else 1):
            target=path
            if i<h: target += (bit,)
            if i<h-1: target += (1,)
            target += (0,)*(h-len(target))
            costs.setdefault(target,set()).add(powers[choices[bit]]-2*(h-i))
        if i==h:
            return costs.pop(path)
        A,B=[go(path+(bit,),word+(choices[bit],)) for bit in range(2)]
        for x,y in product(A,B):
            assert (x+y+4)&(x+y+3)
            pairs += 1
        return {x+2 for x in A|B}
    go((),())
    assert not costs
    for d in range(0,h+1):
        assert W//4+2*d <= 34*h
        for a in range(1,T+1,2):
            r = a+2*d
            D = powers[-2] if r%4 == 1 else powers[-1]
            assert D-r+2*d+a==D and 1 <= r <= T+2*h
    return n,pairs,high


if __name__ == "__main__":
    counts()
    results = [check_tree(h) for h in range(2,16)]
    print("Concurrent sibling price exclusions, h=2..15",sum(r[0] for r in results))
    print("Residue checks of lifted requests",sum(r[1] for r in results))
    trees = [adaptive(h) for h in range(2,15)]
    print("Adaptive nodes and sibling pairs through h=14",sum(r[0] for r in trees),sum(r[1] for r in trees))
    print("Largest simultaneous distinct-color count",max(r[2] for r in trees))
