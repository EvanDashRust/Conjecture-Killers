"""Control the order and arithmetic steps in one_foot_signed.md. Python 3.10+."""
from itertools import combinations, permutations, product
from math import gcd

def ordered_endpoints():
    # Place the two endpoints of each of five named chords in ten sites.
    def step(rem,done):
        if not rem:
            yield done
        else:
            for ij in combinations(rem,2):
                yield from step([a for a in rem if a not in ij],done+[ij])
    yield from step(list(range(10)),[])

def common_bin():
    freq = [0,0,0]
    for endpoints in ordered_endpoints():
        r = endpoints[0]
        left, right, cover = [], [], []
        for p in endpoints[1:]:
            (left if p[0] > r[0] else right if p[1] < r[1] else cover).append(p)
        for kind,lst in enumerate((left,right,cover)):
            if len(lst)>=2:
                freq[kind]+=1
                if kind==1:
                    r = (9-r[1],9-r[0])
                    lst=[(9-y,9-x) for x,y in lst]
                s,t = sorted(lst,key=lambda p:p[1])[:2]
                assert max(r[0],s[0]) < s[1] < t[1]
                assert len(set(r+s+t)) == 6
                break
        else:
            assert False
    return freq

def residues():
    total = 0
    for xa in [1,2,4,8,16]:
        for ya,za in product(range(1,25), repeat=2):
            for x,y,z in ((xa,ya,za),(ya,xa,za),(ya,za,xa)):
                a,b,c = x+y,x+z,y+z
                assert abs(2*a+2*b-(a+b+c)) == 2*x
                for u in range(1,60,2):
                    assert gcd(2*a,2*b,a+b+c,u)==1
                    total += 1
    return total

def wedge():
    cases = 0
    # The bin indices need not be in the order x,y,z. z is separate.
    for x,y,z in product(range(3), repeat=3):
        if z in (x,y):
            continue
        pairs = {tuple(sorted(p)) for p in ((x,y),(x,z),(y,z)) if p[0]!=p[1]}
        for bits in product((0,1),repeat=len(pairs)):
            heavy = {p for p,v in zip(pairs,bits) if v}
            if any([x,y,z].count(i)==1 and not any(i in p for p in heavy)
                   for i in (x,y,z)):
                continue
            assert any(z in p for p in heavy)
            assert len(heavy)>=2 or x==y
            cases += 1
    return cases

def local():
    total = 0
    # Forward order in both x and y, in one physical bin.
    for a,b,c,d in combinations(range(15),4):
        for x1,y1,x2,y2 in ((a,b,c,d),(a,c,b,d)):
            for price1 in range(1,y1-x1+1):
                for price2 in range(1,y2-x2+1):
                    mass = x2-x1+y2-y1
                    if x2<y1 and mass<price1+price2:
                        continue
                    assert mass >= min(price1,price2)
                    total += 1
    return total

def antipodal():
    used = {"x":(2,3),"y":(1,2),"z":(3,1)}
    draws=0
    for bins in permutations("xyz"):
        a,b,c = bins
        if (a,b,c) not in (tuple("xyz"),tuple("yzx"),tuple("zxy")):
            used2 = {"x":used["y"],"y":used["x"],"z":used["z"]}
        else:
            used2 = used
        names = used2[a]+used2[b]+used2[c]
        assert names[:3] == names[3:]
        assert sorted(names[:3]) == [1,2,3]
        for p,q in ((1,4),(5,2),(3,6)):
            assert names[p-1] == names[q-1]
        draws += 1
    return draws

if __name__=="__main__":
    print("five shared-bin contacts, by case:",common_bin())
    print("odd correction checks:",residues())
    print("surviving bin/edge patterns:",wedge())
    print("ordered shared-bin price tests:",local())
    print("antipodal rethreadings:",antipodal())
