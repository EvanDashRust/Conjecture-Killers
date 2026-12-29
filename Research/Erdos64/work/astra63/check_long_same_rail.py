"""Finite order controls for long_same_rail, using synthetic private links."""
from collections import Counter
from itertools import product, permutations
from random import Random


def lace(v,s0,sh):
    # x contacts 1, ..., h+1 are in increasing order before all v contacts.
    # v contacts decrease. Suffixes 0 and h may touch the A rail again.
    h = len(v)-1
    btip = -10
    suffix0 = [v[0],*s0,btip]
    suffixh = [v[-1],*sh,btip]
    tops = [max(suffix0),max(suffixh)]
    marks=set(suffix0+suffixh)
    gaps={}
    for i in range(1,h):
        gaps.setdefault(sum(q<v[i] for q in marks),[]).append(i)
    take=max(gaps.values(),key=len)
    assert len(take)*(len(marks)-1)>=h-1
    ids=take[:len(take)//2*2]+[h]
    result=[]
    def turn(a,b):
        result.extend(range(a,b+(1 if b>a else -1),1 if b>a else -1))

    # Keep the entire old entry and exit portions. Trace each selected
    # ear with a tagged open interior and use actual v and x turns.
    turn(0,ids[0])
    for j,i in enumerate(ids):
        x=i+1
        if j % 2:
            result.extend([-100-i,x])
            result.extend(range(x+1,ids[j+1]+1))
        else:
            result.extend([x,-100-i,v[i]])
            if j+1 < len(ids):
                turn(v[i]-1,v[ids[j+1]])
    if tops[1]>tops[0]:
        final=suffixh[:suffixh.index(tops[1])+1]
    else:
        final=suffixh[:-1]+list(reversed(suffix0[suffix0.index(tops[0]):]))
    assert result[-1]==final[0]
    result.extend(final[1:])
    turn(max(tops)+1,max(tops)+2)
    assert len(set(result))==len(result)
    return (tops[1]>tops[0],len(ids)>1)


def run():
    c=Counter()
    for n in range(3,9):
        v=[100+3*i for i in reversed(range(n))]
        slots=[i for i in range(98,100+3*n) if i not in v]
        for a,b in product(range(3),repeat=2):
            for more in permutations(slots,a+b):
                c[lace(v,more[:a],more[a:])]+=1
    print("nested groups, exhaustive small extra contacts",sum(c.values()))
    print("last suffix exits first, nonempty interior turns",sorted(c.items()))
    assert len(c)==4
    rng=Random(64119)
    for _ in range(12400):
        n=rng.randrange(9,100)
        v=[1000+3*i for i in reversed(range(n))]
        slots=[i for i in range(900,1000+3*n+100) if i not in v]
        a,b=rng.randrange(10),rng.randrange(10)
        more=rng.sample(slots,a+b)
        lace(v,more[:a],more[a:])
    print("seeded longer groups",12400)


if __name__=="__main__":
    assert __debug__
    run()
