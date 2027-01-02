"""Finite geometric checks for a fresh contact and the final arm."""
from itertools import combinations
from math import ceil
import random
import networkx as nx

rng = random.Random(887)
triples = 0
for a,b,c in combinations(range(1,17),3):
    for j in range(1,11):
        p,q,r = a+j,j+c,a+c
        assert p+q-r == 2*j > 0
        triples += 1
trials = 0
for _ in range(200):
    d = rng.randrange(30,100)
    P = list(range(d+1))
    W = [("b",i) for i in range(d+1)]
    y = -1
    X = nx.path_graph(P)
    nx.add_path(X,W)
    legs = [0]+sorted(rng.sample(P[1:-1],4))+[d]
    for i in legs:
        X.add_edge(i,W[i])
    for i in range(0,d+1,2):
        if i not in legs:
            X.add_edge(i,y)
    assert nx.is_biconnected(X)
    x,v = legs[0],legs[-1]
    witnesses = [a for a in nx.cycle_basis(X) if x in a and W[x] in a and
                 abs(a.index(x)-a.index(W[x])) in [1,len(a)-1]]
    assert witnesses
    path = [x]+W[x:v+1]+[v]
    short = [i for i in range(x+1,v) if X.has_edge(i,y)]
    if len(short)<2:
        continue
    first,last = short[0],short[-1]
    bypass = P[x:first+1]+[y]+P[last:v+1]
    K = nx.Graph()
    nx.add_path(K,path)
    nx.add_path(K,bypass)
    assert nx.is_biconnected(K)
    assert set(path)&set(bypass) == {x,v}
    trials += 1
placements = 0
for _ in range(5000):
    D = rng.randrange(10**7,10**9)
    q = rng.randint(ceil(D/3),2*D//3)
    speed = rng.randint(2,200)
    a = rng.randint(1,int(4*D**0.4))
    low = rng.randint(1,D//100)
    power = 1 << ((D//8-1).bit_length()-1)
    assert D/16 <= power < D/8
    target = q-power+a+low+4*speed
    j = target+rng.randint(-speed,speed)
    fee = rng.randint(1,speed)
    assert 0 <= j < q-D/25
    correction = power-(q-j+a+fee+low)
    assert 2*speed <= correction <= 5*speed
    placements += 1
print("Positive tripod legs",triples)
print("True two-contact core and bypass checks",trials)
print("Angular target placements",placements)
print("All checks passed")
