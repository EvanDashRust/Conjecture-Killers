"""Literal weighted-graph check of a cycle in the ladder/component incidence graph."""
from itertools import product,permutations

from random import Random


def rail(i,side):
    return tuple((i,side,k) for k in (range(4) if not side else range(3,-1,-1)))


def local(i,typed,prices,R=12):
    answer=[]
    x,y=rail(i,0),rail(i,1)[::-1]
    def segment(Q,s,t):
        lo,hi=sorted((s,t))
        answer.extend((Q[j],Q[j+1],1) for j in range(lo,hi))
    sides=[(0,0),(1,1),(0,1),(1,0),(0,1),(1,0)][typed]
    if typed==0:
        segment(y,0,3)
        segment(x,0,1);segment(x,2,3)
    elif typed==1:
        segment(x,0,3)
        segment(y,0,1);segment(y,2,3)
    else:
        spare=0 if typed<=3 else 3
        answer.append((x[spare],y[spare],R))
        for pos,side in enumerate(sides,1):
            segment((x,y)[side],3-spare,pos)
    for pos,side in enumerate(sides,1):
        d=prices[pos-1]
        answer.append(((i,side,pos),(i,2,pos),d if side==0 else R-d))
    return answer


def solve(order,values,flips):
    n=len(values)
    outside=[]
    last='a'
    for j,side in order:
        r=rail(j,side)
        outside.append((last,r[0],1))
        last=r[-1]
    outside.append((last,'b',1))
    for j,b in enumerate(flips):
        k=(j+1)%n
        outside.append(((j,2,1+b),(k,2,2-flips[k]),1))
    choices=[[local(i,t,p) for t in range(6)] for i,p in enumerate(values)]
    for trial in product(*choices):
        edges=outside+sum(trial,[])
        size=sum(c for x,y,c in edges)
        if size<(8*n+1)+6*n or any(sum(c for x,y,c in trial[i])<12 for i in range(n)):
            continue
        G={}
        for x,y,c in edges:
            G.setdefault(x,[]).append(y)
            G.setdefault(y,[]).append(x)
        assert len(G['a'])==len(G['b'])==1
        assert all(len(a)==2 for x,a in G.items() if x not in ('a','b'))
        seen={'a'}
        stack=['a']
        while stack:
            x=stack.pop()
            for y in set(G[x])-seen:
                seen.add(y)
                stack.append(y)
        if len(seen)==len(G):
            return size-(8*n+1)
    raise AssertionError((order,values,flips))


if __name__=="__main__":
    assert __debug__
    rng=Random(9081)
    for n in (2,3):
        orders=list(permutations(product(range(n),range(2))))
        results=[]
        for order in orders:
            for flips in product(range(2),repeat=n):
                choices=list(product((1,11),repeat=2*n)) if n==2 else [
                    [rng.randrange(1,12) for j in range(2*n)]]
                for prices in choices:
                    results.append(solve(order,list(zip(prices[::2],prices[1::2])),flips))
        print("ladders",n,"distinct exterior orders",len(orders),
              "checked",len(results),"smallest witnessed gain",min(results))
