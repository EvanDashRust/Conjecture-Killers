"""Small arithmetic controls on collinear_points.md.

Exercises the disjoint prefix selection and the lift using a fresh
occurrence for each pair. The existence of good lists in the theorem
uses a variance argument, not random search success.
"""
from itertools import combinations
from random import Random
from collections import Counter
rng=Random(772839)

def cycle(edges,g):
    counts=Counter(edges.values())
    target=max(counts,key=counts.get)
    assert counts[target]>=124
    n=32
    adj=[set() for i in range(n)]
    for (x,y),t in edges.items():
        if t==target:
            adj[x].add(y); adj[y].add(x)
    for x,y in combinations(range(n),2):
        both=sorted(adj[x]&adj[y])
        if len(both)>=2:
            return [x,both[0],y,both[1]],target
    raise AssertionError("no four-cycle")

def visit(g,D):
    # Every connector receives a price in [1,D].  A block has a direct
    # route between its outer labels. In the first two power cases one
    # can instead visit its middle label by two actual transitions.
    q=32;l=160*D
    junctions=list(combinations(range(q),2))
    common={}
    colors={}
    target=1<<(l*D//3-1).bit_length()
    for num,pair in enumerate(junctions):
        costs=[]
        for i in range(l):
            price=rng.randint(4,D-1)
            link=rng.randint(3,D)
            costs.append((price,link))
        first=rng.randint(2,D)
        total=first
        final=rng.randint(2,D)
        for i,(price,link) in enumerate(costs):
            if total+price+final>target-4:
                break
            last=total+price+final
            total+=price+link
        else:
            raise AssertionError("no prefix")
        assert i>=l//16 and 0<=target-4-last<=3*D
        j=(last-target)%g
        colors[pair]=j
        for wanted in (target+j,target+j-g):
            how=(wanted-last)//g
            assert 0<=how<=i
        common[pair]=(num,last,i)
    circ,color=cycle(colors,g)
    low=4*color//g
    links=0;cost=0;names=set(circ)
    for ix,(x,y) in enumerate(zip(circ,circ[1:]+circ[:1])):
        num,old,i=common[tuple(sorted((x,y)))]
        goal=target+color-(g if ix<low else 0)
        how=(goal-old)//g
        assert 0<=how<=i
        hops=1
        for a in range(i):
            first=3*(num*l+a)+32
            current=[first,first+2]
            if a<how and g>1:
                current.insert(1,first+1)
            assert names.isdisjoint(current)
            names.update(current)
            hops+=len(current)
        links+=hops
        cost+=old+g*how
    assert links==len(names)
    assert cost==4*target and cost&(cost-1)==0
    return links

def sample_variance():
    # Test the covariance estimate for nonconsecutive positions exactly.
    from fractions import Fraction
    for n in range(4,30):
        w=[[0 if i==j else rng.randint(1,40) for j in range(n)] for i in range(n)]
        total=sum(map(sum,w))
        so=0
        for i,j in combinations(range(n),2):
            rem=sum(w[a][b] for a in range(n) for b in range(n)
                    if a not in (i,j) and b not in (i,j))
            so+=(w[i][j]+w[j][i])*rem
        cov=Fraction(so,n*(n-1)*(n-2)*(n-3))
        mu=Fraction(total,n*(n-1))
        assert cov<=mu*mu*Fraction(n*(n-1),(n-2)*(n-3))
    print("exact nonadjacent product bounds checked through order 29")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    sample_variance()
    count=0
    for g in (1,2,4):
        for D in (8,11):
            count+=visit(g,D)
    print("complete junction systems",6)
    print("independent list checks",6*496)
    print("distinct abstract transitions in selected cycles",count)
    print("all assertions passed")
