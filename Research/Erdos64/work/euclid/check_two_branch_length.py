"""Plain reference coverage, monotone discrepancy and adaptive price survival."""
from itertools import product
from collections import Counter
from random import Random


def verify_slack(cnt):
    for k in range(1,8):
        for losses in product(range(4),repeat=k):
            p=[]
            v=1
            for excess in reversed(losses):
                v+=2+excess
                p.append(v)
            p.reverse()
            d=[x-2*(k-i) for i,x in enumerate(p)]
            assert d==sorted(d,reverse=True) and min(d)>=0
            spare=sum(p)-k*(k+1)
            assert all((i+1)*x<=spare for i,x in enumerate(d))
            cnt["monotone profiles"]+=1


def window_test(cnt,rng):
    for H in [2**j+d for j in range(10,17) for d in range(-2,3)]:
        D=1<<(H.bit_length()-1)
        anchors=(7,H//37,H//10-7)
        R={0}
        x=0
        gaps=set()
        while x<=H:
            if rng.randrange(180)==0:
                dx=rng.randint(1,5)
                gaps.update(range(x,x+dx+1))
                x+=dx
            x+=2
            R.add(x)
        for a in anchors:
            A=set(rng.sample(range(1,H//10+1),H//45))|set(range(a,a+8))
            hits=Counter()
            lost=0
            for y in sorted(A):
                hi=D-y-a
                lo=hi-7
                assert lo*4>=H and hi<=H
                options=[r for r in range((lo+1)//2,hi//2+1) if r in R]
                if not options:
                    assert any(r in gaps for r in range((lo+1)//2-1,hi//2+2))
                    lost+=1
                    continue
                r=options[0]
                t=D-y-2*r
                assert a<=t<=a+7
                hits[t]+=1
                cnt["exact reflections"]+=1
            assert 8*max(hits.values())>=len(A)-lost
            cnt["uncovered"]+=lost
            cnt["runs"]+=1


def probability(cnt,rng):
    # Condition on one instruction list. A deterministic segment can kill a
    # price. At a bit the allowed branches may depend on the entire prefix.
    for depth in range(1,16):
        for _ in range(16):
            alive=[0]
            hit=Counter()
            for lev in range(depth):
                after=[]
                for charge in alive:
                    mask=rng.choice([0,1,2,3,3,3,3])
                    if mask in (1,2):
                        after.append(charge+1)
                        hit[charge+1]+=1<<(depth-lev-1)
                    elif mask==3:
                        after.extend([charge]*2)
                alive=after
            assert all(n<=1<<(depth-t) for t,n in hit.items())
            cnt["adaptive trees"]+=1
            cnt["forced thresholds"]+=len(hit)


if __name__=="__main__":
    cnt=Counter()
    rng=Random(644411)
    verify_slack(cnt)
    window_test(cnt,rng)
    probability(cnt,rng)
    print(sorted(cnt.items()))
