"""Local arithmetic checks for v_two_lead_spread.md."""
from itertools import product
from math import isqrt
from random import Random
from fractions import Fraction
from check_folded_spread import packet

D,W,E='DWE'


def power(n):
    return n>=4 and (n&(n-1))==0


def hit(lo,hi):
    return 1<<max(2,(lo-1).bit_length())<=hi


def pair_tests():
    count=0
    for a,b in product(range(4,170),repeat=2):
        for direct in (True,False):
            for j in (1,2):
                n=a+j+(1 if direct else b)
                hi=2*a-1+j+(1 if direct else 2*b-1)
                assert hit(n,hi)!=power(n-1)
                if power(n-1):
                    assert hit(n+6-2*j,hi+6-2*j)
                count+=1
    print('price pairs and opposite six-cycle arcs',count)


def allowed(labels):
    if E not in labels:
        return False
    a,b,c=labels
    if (a==b==W or b==c==W or a==c==D):
        return False
    if b==E and W in (a,c):
        return False
    if b==D and W in (a,c):
        return False
    if b==E and a==c==D:
        return False
    if W not in labels:
        for ps in product(range(2),repeat=3):
            if all((ps[i]+ps[j]+(j-i==2))%2==0 if labels[i]==labels[j] else
                   (ps[i if labels[i]==E else j]+j-i)%2==0
                   for i in range(3) for j in range(i+1,3)):
                raise AssertionError(labels)
        return False
    return True


def local_tests():
    admissible=[''.join(t) for t in product('DWE',repeat=3) if allowed(t)]
    assert set(admissible)=={'DWE','EWD','EWE'}
    assert not any(s[1:]==t[:2] for s,t in product(admissible,repeat=2))
    for lab in product('DWE',repeat=3):
        if E not in lab or lab.count(D)>=2 or lab.count(W)>=2:
            continue
        for prices in product(range(4,6),repeat=lab.count(E)):
            if D in lab:
                assert not all(power(x+2) for x in prices)
            else:
                assert not all(power(x+y+1) for x,y in zip(prices,prices[1:]))
    print('unexcluded consecutive triples',admissible)


def lead_tests():
    # Physical double turn replay, now permitting lead four.
    n=0
    for u in product(range(1,5),repeat=3):
        for v in product(range(1,5),repeat=3):
            packet(u,v,25)
            n+=1
    print('physical turns',n)
    # Group j distinct weights in one residue. Sort into batches.
    rng=Random(721)
    groups=0
    for j in range(1,5):
        for residue in range(j):
            ws=sorted(rng.sample(list(range(3000+residue,5999,j)),120))
            means=[]
            for i in range(0,120,j):
                group=ws[i:i+j]
                w=sum(group)//j
                sums={0,2*sum(group),2*(sum(group)-j)}
                assert sums=={0,2*j*w,2*j*(w-1)}
                means.append(w)
                groups+=1
            assert len(set(means))==len(means)
    print('residue batches',groups)


def four_tests():
    rng=Random(460)
    n=0
    for i in range(4,20):
        B=2**i
        r=1+isqrt(B-1)
        for _ in range(512):
            a,b=rng.randrange(1,r),rng.randrange(1,r)
            if B+2-a-b<7*r:
                continue
            g=rng.randint(7*r,B+2-a-b)
            x=[0,a,a+g,a+g+b]
            e=[rng.randint(0,1) for _ in x]
            prices=[rng.randint(100*B+1,10**4*B) for _ in x]
            def lower(i,j,take_max):
                d=x[j]-x[i]+e[i]+e[j]
                # extremize independently over all allowed errors
                res=(d+1)//2 if take_max else 1
                assert 1<=res and 2*res<2+d
                return prices[i]+prices[j]+d-res
            for z in (True,False):
                delta=(lower(0,2,z)+lower(1,3,z)
                        -lower(0,1,not z)-lower(2,3,not z))
                assert 0<delta<90*B
            n+=1
    print('four-position extremal tests',n)


def probability_tests():
    # maximize E[pure - 3 good - 2 runs - 2 forced bad continuations]
    state={s:Fraction(0) for s in 'GBP'}
    n=0
    for _ in range(90):
        ns={}
        for prev in 'GBP':
            costs=[]
            for t in product('GBP',repeat=2):
                c=sum(state[s]+int(s!='P')-3*int(s=='G')
                    -2*int(s!='P' and prev=='P') for s in t)/2
                c-=2*int(prev=='B' and t==('B','B'))
                costs.append(c)
                n+=1
            ns[prev]=max(costs)
        assert ns['P']<=0
        state=ns
    print('fair-choice tests',n)


if __name__=='__main__':
    pair_tests()
    local_tests()
    lead_tests()
    four_tests()
    probability_tests()
