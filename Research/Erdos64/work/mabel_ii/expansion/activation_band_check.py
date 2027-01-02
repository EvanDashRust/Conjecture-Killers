"""Weighted checkpoint, short-exit and retained/unused rail controls."""
from collections import Counter
from bisect import bisect_left
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'astra63'))
from check_gap_parity import trails

C = Counter()
rng = Random(640212)


def ranks():
    for _ in range(350):
        n, l = 90, rng.randrange(4, 60)
        starts = sorted(rng.sample(range(n), l))
        ends = sorted(rng.sample(range(n), l))
        r = [bisect_left(starts, i) for i in range(n)]
        s = [bisect_left(ends, i) for i in range(n)]
        mass = Counter(r)
        y = {}
        for x in range(n):
            options = [p for p in range(n) if abs(r[x]-s[p]) <= 3]
            if options and mass[r[x]] <= 5:
                y[x] = rng.choice(options)
        v = [1 + Counter(y.values())[p] for p in range(n)]
        assert sum(v) <= 2*n and max(v) <= 36
        C['pointer assignments'] += len(y)
        xi = [sum(v[:j])*2+v[j] for j in range(n)]
        for i in range(n):
            j = rng.randrange(i, n)
            assert 2*sum(v[i:j+1]) <= xi[j]-xi[i]+4*max(v)
            C['weighted intervals'] += 1
        for _ in range(24):
            a,b,c,d = sorted(rng.sample(range(n),2)) + sorted(rng.sample(range(n),2))
            common = [j for j in range(l)
                      if a <= starts[j] <= b and c <= ends[j] <= d]
            if common:
                assert common == list(range(common[0],common[-1]+1))
            allowed = {p for p in r[a:b+1] if s[c]-3 <= p <= s[d]+3}
            assert len(allowed) <= len(common)+8
            C['paired rank counts'] += 1


def weighted_gaps():
    for _ in range(2000):
        n = 1000
        H = sorted(rng.sample(range(1,n),rng.randrange(1,14)))
        H = [0] + H + [n]
        w = [1]*n
        for k in range(5):
            w[rng.randrange(n)] += rng.randrange(40,150)
        u = [[0,0] for _ in H[1:]]
        for j in range(24):
            rng.choice(u)[rng.randrange(2)] += 3
        loss = 0
        for p,q,(a,b) in zip(H,H[1:],u):
            t = max(0,q-p-a-b)
            uncovered = sum(w[p+a:p+a+t])
            assert uncovered >= t
            if uncovered < 12:
                loss += q-p
                assert q-p <= a+b+12
            else:
                C['weighted gaps with short physical remainder'] += int(t<12)
        assert loss <= 72+12*(len(H)-1)
        C['root systems'] += 1


def line(a,b):
    step = 1 if a<=b else -1
    return list(range(a,b+step,step))


def check_path(P,start,end,edges):
    assert P[0]==start and P[-1]==end and len(P)==len(set(P))
    assert all(frozenset((a,b)) in edges for a,b in zip(P,P[1:]))


def add(edges,P):
    edges.update(frozenset((a,b)) for a,b in zip(P,P[1:]))


def physical_lift():
    # Each segment has its two departure positions at offsets 18 and 182.
    for n in range(2,7):
        for _ in range(50):
            lo = [rng.choice([j for j in range(n+1) if j!=i]) for i in range(n)]
            hi = [rng.choice([j for j in range(n+1) if j!=i+1]) for i in range(n)]
            systems = list(trails(lo,hi))
            assert len(systems)>=2 and len(systems)%2==0
            Q = rng.choice([t for t in systems if any(a or b for i,a,b,z in t)])
            W = [0]
            changes = []
            edges = set()
            add(edges,list(range(n*200+1)))
            for i,a,b,orient in Q:
                L,U = 200*i,200*i+200
                path = line(L+18*a,U-18*b)
                if a:
                    h = 200*lo[i]
                    arc = [h,('primary',i,0),L+18]
                    path = arc[:-1]+path
                    add(edges,arc)
                    changes.append((h,L+18,1))
                if b:
                    h = 200*hi[i]
                    arc = [U-18,('primary',i,1),h]
                    path = path+arc[1:]
                    add(edges,arc)
                    changes.append((h,U-18,-1))
                if orient<0:
                    path.reverse()
                assert W[-1]==path[0]
                W += path[1:]
            check_path(W,0,n*200,edges)
            C['real endpoint assignments'] += 1
            for h,x,sign in changes:
                pos = W.index(h)
                inc = 1 if pos+2<len(W) and W[pos+2]==x else -1
                Z = W if inc==1 else W[::-1]
                p = Z.index(h)
                assert Z[p+2:p+42]==[x+sign*j for j in range(40)]
                # Also realize one direct offer in the original lift.
                W1 = Z[:p+1]+[('extra',h,x)]+Z[p+1:]
                add(edges,W1[p:p+3])
                check_path(W1,Z[0],Z[-1],edges)
                C['direct choices'] += 1
                y = x+39*sign
                A = [x+sign*t for t in range(3,36,3)]
                # Try opposite bins skipped entirely, retained, or cut.
                for ptr in [h+1,h-11,rng.randrange(n*200-10)]:
                    B = line(ptr,ptr+10)[::-sign]
                    if min(B)<0 or max(B)>n*200 or h in B:
                        continue
                    if set(B).intersection(line(x,y)):
                        continue
                    index = {v:i for i,v in enumerate(Z)}
                    pairs = [(j,j+1) for j in range(10)
                             if (B[j] not in index and B[j+1] not in index)
                             or (B[j] in index and B[j+1] in index and
                                 abs(index[B[j]]-index[B[j+1]])==1)]
                    assert pairs
                    j,k = rng.choice(pairs)
                    cuts = [A[j],A[k],B[j],B[k],h,y]
                    assert len(set(cuts))==6
                    prices = set()
                    for c1,c2 in product(range(2),repeat=2):
                        moves = {}
                        for e,(a,b) in enumerate([(A[j],B[j]),(A[k],B[k]),(h,y)]):
                            arc = [a,('ear',e,0)]
                            if (c1,c2,0)[e]:
                                arc.append(('ear',e,1))
                            arc.append(b)
                            add(edges,arc)
                            moves[a,b],moves[b,a]=arc,arc[::-1]
                        if B[j] not in index:
                            route = Z[:index[A[j]]]+moves[A[j],B[j]]+moves[B[k],A[k]]+Z[index[A[k]]+1:]
                            C['omitted interval lifts'] += 1
                        else:
                            forward = index[B[j]] < index[B[k]]
                            if forward:
                                tips = sorted(cuts[:4],key=index.get)
                                row = [1,3,2,4]
                            else:
                                tips = sorted(cuts,key=index.get)
                                row = [1,4,5,3,2,6] if index[h]<index[B[k]] else [1,5,4,2,3,6]
                            route = Z[:index[tips[0]]+1]
                            for t,r in enumerate(row[1:]):
                                end = tips[r-1]
                                if t%2==0:
                                    route.extend(moves[route[-1],end][1:])
                                else:
                                    route.extend(Z[i] for i in line(index[route[-1]],index[end])[1:])
                            route.extend(Z[index[tips[-1]]+1:])
                            C['retained interval lifts'] += 1
                        check_path(route,Z[0],Z[-1],edges)
                        prices.add(len(route)-1)
                    assert prices==set(range(min(prices),min(prices)+3))
                    C['double unit intervals'] += 1


def exponents():
    for K in range(2,34):
        F = 100*(K+4)**3
        P = (K+2)**2+1
        coeff = 10**5*F**P
        assert 200*F**P < coeff//10
        assert F>1+2*(K+4)*K
        assert 8*3<coeff
        C['exponent budgets'] += 1


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ranks()
    weighted_gaps()
    exponents()
    physical_lift()
    for key in ['retained interval lifts','omitted interval lifts','weighted gaps with short physical remainder']:
        assert C[key]>0
    for k in sorted(C):
        print(k,C[k])
