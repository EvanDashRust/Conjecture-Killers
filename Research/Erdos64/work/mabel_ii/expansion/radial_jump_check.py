"""Jump reversals, antichain covers, projection and near-route finite controls."""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


rng = Random(874)
C = Counter()


def all_antichains(m):
    # u and v are integer coordinates in the rescaled triangle of side m.
    points = [(u,v) for u in range(m+1) for v in range(u,m+1)]
    def ordered(a,b):
        return a[0] < b[0] and a[1] < b[1]

    def test(S):
        C["compatible jump lists"] += 1
        if not S:
            return
        starts = {x for x,y in S}
        ends = {y for x,y in S}
        lower = [x for x in S if not any(ordered(y,x) for y in S)]
        upper = list(set(S)-set(lower))
        if any(ordered(x,y) for x in upper for y in upper):
            assert (0,0) in S and (m,m) in S
            assert all(a == 0 or b == m or a+b == m for a,b in S)
            V = [b for a,b in S if a == 0 and 0 < b < m]
            H = [a for a,b in S if b == m and 0 < a < m]
            if V and H:
                assert V == H and len(V) == 1 and 2*V[0] == m
            C["three-element chain classifications"] += 1
        else:
            for group in [lower,upper]:
                if not group:
                    continue
                spans = [b-a for a,b in group]
                first,second = zip(*group)
                assert max(first)-min(first)+max(second)-min(second) == max(spans)-min(spans)
                C["two-antichain covers"] += 1
        if len(starts) == m+1 and (0,0) in S:
            # Finite grid analogue: one vertical point at 1 can survive
            # because no strict interior coordinate occurs between 0 and 1.
            assert all(y == m or (x == 0 and y <= 1) for x,y in S)
            C["horizontal extremal projections"] += 1

    def extend(S,choices):
        test(S)
        for i,x in enumerate(choices):
            new = [y for y in choices[i+1:]
                   if not ordered(x,y) or sum(y)-sum(x)>=m]
            extend(S+[x],new)
    extend([],points)


def reversal():
    for trial in range(500):
        a = rng.randint(5,95)
        g = a+rng.randrange(1,70)
        b = a+g
        x,u = sorted(rng.sample(range(a),2))
        y,v = sorted(rng.sample(range(g+1,b+1),2))
        p = rng.randint(1,6)
        q = rng.randint(1,6)
        arm1 = [x]+[("left",i) for i in range(p-1)]+[y]
        arm2 = [u]+[("right",i) for i in range(q-1)]+[v]
        G = nx.path_graph(b+1)
        nx.add_path(G,arm1)
        nx.add_path(G,arm2)
        trial_path = (list(range(x))+arm1+list(range(y-1,u,-1))
                      +arm2+list(range(v+1,b+1)))
        assert nx.is_simple_path(G,trial_path)
        savings = u-x+v-y-p-q
        assert len(trial_path)-1 == b-savings
        C["physical reversals"] += 1
        if 0 < savings < g:
            assert a < len(trial_path)-1 < b
            C["forbidden intermediate prices on fixtures"] += 1


def geometric_cover():
    for _ in range(2200):
        R = rng.randrange(1,6)
        a = rng.randrange(40,200)
        g = a + rng.randrange(10,180)
        b = a+g
        # Actual left, right and price triples with allowed displacement.
        records = []
        def compatible(first,second):
            x,y,p = first
            u,v,q = second
            s = abs(u-x)+abs(v-y)
            return (x-u)*(y-v)<=0 or s<=p+q or s>=g+p+q
        for _ in range(120):
            x = rng.randrange(0,a-R+1)
            p = rng.randrange(1,R+1)
            y = rng.randint(x+g+p,b)
            item = (x,y,p)
            if all(compatible(item,other) for other in records):
                records.append(item)
        def span(e):
            return e[1]-e[0]
        def earlier(a,b):
            return a[0]<b[0] and a[1]<b[1] and sum(b[:2])-sum(a[:2])>4*R
        low = [a for a in records if not any(earlier(u,a) for u in records)]
        high = [a for a in records if a not in low]
        assert not any(earlier(x,y) for x in high for y in high)
        for family in [low,high]:
            if family:
                starts,ends,_ = zip(*family)
                assert max(starts)-min(starts)+max(ends)-min(ends) <= (
                    max(map(span,family))-min(map(span,family))+16*R)
        m = min(map(span,records))
        D = 1 << (m+R+3).bit_length()
        B = D-R-4
        chosen = max((entry for entry in records if span(entry)<=B),key=span)
        x,y,p = chosen
        tips = {entry[side] for entry in records for side in [0,1]}|{0,b}
        T = sum(all(abs(i-tip)>4*R and abs(i+1-tip)>4*R
                    for tip in tips) for i in range(x,y))
        s = span(chosen)
        assert T >= s-2*(s-m)-max(0,b-B)-200*R
        assert T >= g-a-20*R
        C["selected jump windows"] += 1


def near_contacts():
    for _ in range(300):
        b = rng.randint(20,70)
        G = nx.path_graph(b+1)
        Q = [0]+[("q",j) for j in range(1,b-6)]+[b]
        nx.add_path(G,Q)
        for j in range(5,b-11):
            if rng.random() < 0.2:
                x = rng.randrange(j+1,j+6)
                nx.add_path(G,[Q[j],("r",j),x])
        assert nx.shortest_path_length(G,0,b) == len(Q)-1
        all_price,joins = nx.multi_source_dijkstra(G,list(range(b+1)))
        near = [j for j,w in enumerate(Q) if all_price[w]<=3]
        for j,k in zip(near,near[1:]):
            if k-j<=6:
                continue
            A = joins[Q[j]]
            B = joins[Q[k]]
            assert not set(A)&set(B)
            qsites = set(Q)
            A = A[:1+next(i for i,x in enumerate(A) if x in qsites)]
            B = B[:1+next(i for i,x in enumerate(B) if x in qsites)]
            i,l = Q.index(A[-1]),Q.index(B[-1])
            assert j-3<=i<=j and k<=l<=k+3
            x,y = A[0],B[0]
            direct = 1 if x>y else -1
            cycle = A+Q[i+1:l]+B[::-1]+list(range(y+direct,x,direct))
            assert nx.is_simple_path(G,cycle)
            assert G.has_edge(cycle[0],cycle[-1])
            C["trimmed two-contact cycles"] += 1


if __name__ == "__main__":
    for m in [3,4,5]:
        all_antichains(m)
    reversal()
    geometric_cover()
    near_contacts()
    for key in sorted(C):
        print(key,C[key])
    print("All checks passed")
