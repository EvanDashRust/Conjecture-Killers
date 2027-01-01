"""Finite binary controls for two_turn_radical. No graph class extrapolation."""
from itertools import combinations, product
from collections import Counter
from random import Random
from check_dyadic_slack_rank import cycle_masks, union_list, power, val

C = Counter()
R = Random(77564)


def basis(xs):
    piv = {}
    for z in xs:
        while z:
            i = z.bit_length()
            if i not in piv:
                piv[i] = z
                break
            z ^= piv[i]
    return list(piv.values())


def span(bs):
    a = [0]
    for b in bs:
        a += [x^b for x in a]
    return a


def gram(bs,mask):
    return [sum(((x&y&mask).bit_count()%2)<<j for j,y in enumerate(bs)) for x in bs]


def check(n,E):
    en = union_list(cycle_masks(n,E))
    vals = [R.randint(4,10) for e in E]
    M = sum((a%2)<<i for i,a in enumerate(vals))
    deg = {}
    for x,cs in en:
        a = sum(v for i,v in enumerate(vals) if x>>i&1)
        b = sum(power(c.bit_count()+3) for c in cs)
        assert a>=b
        deg[x]=(a,a-b)
    assert len(deg)==len(en)
    for i in range(100):
        x,y=R.sample(range(n),2)
        clear = sum(1<<k for k,e in enumerate(E) if x in e or y in e)
        L = basis(s for s in deg if not s & clear)
        z = R.sample(list(deg),R.randrange(5))
        V = basis(L+z)
        r = len(V)
        Z=P=0
        for s in span(V):
            a,b=deg[s]
            Z ^= 1<<a
            P ^= 1<<b
        assert val(Z) >= r
        assert (val(Z)==r) == (len(basis(gram(V,M))) == r)
        assert val(Z^P) >= r+3
        C['principal determinant and correction']+=1
        C['nonsingular principal'] += val(Z)==r


for k in range(3,8):
    E=[(i,(i+1)%k) for i in range(k)]+[(k+i,k+(i+1)%k) for i in range(k)]
    for _ in range(4):
        p=list(range(k))
        R.shuffle(p)
        check(2*k,E+[(i,k+p[i]) for i in range(k)])
# All symmetric matrices on 5 variables, extending a fixed nonsingular singleton.
for code in range(1<<14):
    B = [1,0,0,0,0]
    h=0
    for i in range(5):
        for j in range(max(i,1),5):
            b=(code>>h)&1
            B[i]|=b<<j
            B[j]|=b<<i
            h+=1
    assert h==14
    def nonsingular(S):
        mask=sum(1<<i for i in S)
        return len(basis([B[i]&mask for i in S]))==len(S)
    good=not any(nonsingular([0]+list(J)) for k in (1,2)
                 for J in combinations(range(1,5),k))
    assert good==(len(basis(B))==1)
    C['symmetric extensions']+=1
    if good:
        rad=[i for i in range(32) if all((i&row).bit_count()%2==0 for row in B)]
        assert len(rad)==len({i>>1 for i in rad})==16
        C['radicals with all states']+=1
for k in sorted(C):
    print(k,C[k])
