"""Finite tests of the mixed-tripod block and reversal calculations.

These are geometry controls. No maximum-degree or longest-path theorem
is inferred from the test data.
"""
from collections import Counter
from itertools import combinations
from random import Random

rng = Random(640380)
stats = Counter()


def greedy(X, Y):
    pivots = [0]
    n = len(X)
    while True:
        i = pivots[-1]
        use = [j for j in range(n) if X[j] <= Y[i] < Y[j]]
        if use:
            pivots.append(max(use, key=Y.__getitem__))
        else:
            new = next((j for j in range(n) if X[j] > Y[i]), None)
            if new is None:
                break
            pivots.append(new)
    assert all(X[a] < X[b] and Y[a] < Y[b]
               for a, b in zip(pivots, pivots[1:]))
    assert all(X[b] > Y[a] for a, b in zip(pivots, pivots[2:]))
    return pivots


def arc(a, b):
    return list(range(a,b+1)) if a<=b else list(range(a,b-1,-1))


def trial(n):
    X = [5*i for i in range(n)]
    Z = sorted(rng.choices(range(8*n+100, 10*n+110), k=n), reverse=True)
    Y = []
    for i in range(n):
        used = {Y[j] for j in range(i) if Z[j] == Z[i]}
        Y.append(rng.choice([b for b in range(X[i]+2, X[i]+60) if b not in used]))
    piv = greedy(X,Y)
    K = len(piv)
    stats["pivots"] += K
    assert len({Z[i]-Y[i]-8 for i in piv}) == K
    touched = 0
    protrude = []
    inside = []
    for t,i in enumerate(piv):
        end = piv[t+1] if t+1<K else n
        protrude.append([])
        inside.append([])
        for j in range(i+1,end):
            assert X[j] <= Y[i]
            touched += 1
            if X[j] == Y[i]:
                continue
            if Y[j] > Y[i]:
                assert t+1<K and Y[j]<=Y[piv[t+1]]
                # Both local x,y prices are two here.
                a = Y[i]-X[i]-2
                b = Y[j]-X[j]-2
                c = Y[j]-X[i] - (4+Y[i]-X[j])
                assert a+b-c == 2*(Y[i]-X[j])
                stats["protruding reversals"] += 1
                protrude[t].append(j)
            else:
                inside[t].append(j)
    assert touched + K == n
    for t in range(K-4):
        assert Y[piv[t+1]] < X[piv[t+4]]

    for parity in (0,1):
        ties = [[],[],[]]
        helpers = []
        for t in range(parity,K,2):
            i = piv[t]
            retained = []
            for j in inside[t]:
                if Y[j]==Y[i]:
                    ties[0].append(j)
                elif Z[j]==Z[i]:
                    ties[1].append(j)
                elif t+2<K and Z[j]==Z[piv[t+2]]:
                    ties[2].append(j)
                else:
                    assert Y[j] < Y[i] and Z[j] < Z[i]
                    if t+2<K:
                        assert Z[j] > Z[piv[t+2]]
                    retained.append(j)
            if retained:
                helpers.append((i, rng.choice(retained)))
        for group in ties:
            assert len({Z[i]-Y[i]-8 for i in group}) == len(group)
            stats["tie charges"] += len(group)
        # Two paths from the two ends of Q, joined at the final middle.
        end = 10*n+130
        A, B = [0], [end]
        right, left = 0, end
        backwards = False
        for i,j in helpers:
            a = rng.choice((X[j],Y[j]))
            assert right <= a < Y[i] < Z[j] < Z[i] <= left
            forward = arc(right,a)[1:] + [('arm',j),Z[j]]
            reverse = arc(left,Z[i])[1:] + [('arm',i),Y[i]]
            A.extend(reverse if backwards else forward)
            B.extend(forward if backwards else reverse)
            right, left = Y[i], Z[j]
            backwards = not backwards
        path = A + arc(A[-1],B[-1])[1:-1] + B[::-1]
        assert len(path)==len(set(path))
        assert all(abs(i-j)==1 for i,j in zip(path,path[1:])
                   if isinstance(i,int) and isinstance(j,int))
        if helpers:
            stats["simultaneous paths"] += 1
            stats["swaps used"] += len(helpers)


for _ in range(1200):
    trial(rng.randint(8,60))
for key in sorted(stats):
    print(key, stats[key])
