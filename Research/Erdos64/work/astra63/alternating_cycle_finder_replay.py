"""Replay the constructive proof on the saved controls and on genuine extra seams."""
from collections import Counter
from random import Random
from itertools import product
from alternating_cycle_finder import graph_of, find_cycle
from pentagon_one_omission_controls import DISTINCT,REPEATED
from pentagon_matching_probe import sample


def instances(rows):
    n=5*len(rows)
    triangles=[tuple(range(n+3*i,n+3*i+3)) for i in range(n//3)]
    pents=[tuple(range(5*j,5*j+5)) for j in range(len(rows))]
    used=Counter()
    seams=[]
    for i,p in enumerate(rows):
        for j,label in enumerate(p):
            seams.append((triangles[label][used[label]],pents[i][j]))
            used[label]+=1
    return triangles,pents,seams


def check(T,P,S):
    cycle,kind=find_cycle(T,P,S)
    adj=graph_of(T,P,S)
    assert len(cycle)==len(set(cycle))>=4
    assert len(cycle)&(len(cycle)-1)==0
    assert all(y in adj[x] for x,y in zip(cycle,cycle[1:]+cycle[:1]))
    return kind,len(cycle),max(map(len,adj.values()))


def main():
    rng=Random(64355)
    counts=Counter()
    for rows in (DISTINCT,REPEATED):
        T,P,S=instances(rows)
        for _ in range(36):
            rng.shuffle(T)
            rng.shuffle(P)
            counts[check(T,P,S)]+=1
    print('saved 90-site cases under 36 seeded reorderings each:',sorted(counts.items()))
    counts.clear()
    for _ in range(120):
        T,P,S=instances(sample(rng,9))
        nonedges=list(set(product((x for r in T for x in r),(x for r in P for x in r)))-set(S))
        extra=rng.sample(sorted(nonedges),rng.randint(1,10))
        counts[check(T,P,S+extra)]+=1
    print('120 augmented 90-site hosts, certificate counts:',sorted(counts.items()))


if __name__=='__main__':
    main()
