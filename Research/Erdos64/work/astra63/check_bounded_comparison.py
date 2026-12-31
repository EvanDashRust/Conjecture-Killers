"""Finite interface checks for bounded_comparison_matching.

Use python -B check_bounded_comparison.py. Small examples test the contact
and scale bookkeeping. No one-defect or limiting constants are tested.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

C=Counter()
R=Random(407)
anchors=set(range(4))
slots=tuple(combinations(range(4),2))


def passages(G,source,sink,inside):
    stack=[(source,{source},0)]
    out=set()
    while stack:
        v,W,d=stack.pop()
        for u in G[v]-W:
            if u==sink:
                if d>=1:out.add(d+1)
            elif u in inside:
                stack.append((u,W|{u},d+1))
    return out


def make_graph(orders):
    adj=[set() for _ in range(4)]
    supporters={}
    def edge(u,v):
        adj[u].add(v)
        adj[v].add(u)
    for (a,b),r in zip(slots,orders):
        mids=list(range(len(adj),len(adj)+r))
        adj.extend(set() for _ in mids)
        for x,y in zip([a]+mids,mids+[b]):
            edge(x,y)
        if r>=2 and R.randrange(2):
            edge(a,mids[-1])
        for v in mids:
            supporters[v]=(a,b)
    return adj,supporters


def check():
    for _ in range(140):
        G,supp=make_graph([R.randrange(3) for _ in slots])
        marks=set(R.sample(range(4),3))
        n=len(G)
        V=set(range(n))
        for Usize in range(1,n-4):
            for T in combinations(V-marks,Usize):
                U=set(T)
                boundary=set().union(*(G[v] for v in U))-U
                if len(boundary)>2:continue
                A=U&anchors
                # In the K4 skeleton, an unmarked anchor has 3 exterior
                # neighbors after the padding. Test the first exits.
                assert not A
                if len(boundary)!=2:continue
                seen={T[0]}
                L=[T[0]]
                for v in L:
                    for u in G[v]&U-seen:
                        seen.add(u)
                        L.append(u)
                if seen!=U:continue
                types={supp[v] for v in U}
                assert len(types)==1
                a,b=next(iter(types))
                interior={x for x,y in supp.items() if y==(a,b)}
                x,y=boundary
                prices=passages(G,x,y,U)
                top=passages(G,a,b,interior)
                assert prices and top and max(prices)<=max(top)
                C['two-port bound on a private expansion']+=1
        C['padded anchor tests']+=1


def telescopes():
    for _ in range(650):
        n=R.randint(3,16)
        p=[R.randint(-3,3) for _ in range(n)]
        q=[R.randint(-3,3) for _ in range(n)]
        d=R.randint(1,5)
        t=[R.randint(1,5) for _ in range(n)]
        ranges=[]
        acc=0
        for i in range(n):
            lo=q[(i+1)%n]-q[i]-R.randint(0,2)
            hi=lo+R.randint(2,5)
            price=64*t[i]+p[(i+1)%n]-p[i]
            assert price+d*lo>0
            ranges.append(range(lo,hi+1))
            acc+=price
        assert acc==64*sum(t)
        S={0}
        for a in ranges:S={x+y for x in S for y in a}
        assert 0 in S
        C['menu correction by telescoping']+=1


if __name__=='__main__':
    check()
    telescopes()
    print('Closed-support comparison controls')
    for k,v in sorted(C.items()):print(f'{k}  {v}')
    print('All assertions passed')
