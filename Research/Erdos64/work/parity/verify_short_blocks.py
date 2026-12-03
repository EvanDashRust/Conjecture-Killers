"""Independent finite proof of the short-cycle block classification.

No graph canonicalization library. Every accepted extension must explicitly
embed bijectively onto one of the seven fixed templates.
"""
from itertools import permutations,product,combinations
from collections import Counter
from pathlib import Path
from pole_covers import graph6,bits
from verify_known_networks import iso
from rung_paths import findcycle
from quotient_network import path_list

TEMPLATES=['Bw','DqK','EBqg','FGFTO','FANTO','FCS~?','G@PLSg']


def rows(k):return [set(bits(x)) for x in graph6(k)]


def extension_check():
    counts=Counter()
    for code in TEMPLATES:
        G=rows(code);n=len(G)
        for a,nb in enumerate(G):
            for b in nb:
                # Canonically use the smaller endpoint first. Reversal of a
                # cycle supplies this orientation for every shared edge.
                if a>b:continue
                for L in (3,5):
                    for rest in permutations([i for i in range(n+L-2) if i not in (a,b)],L-2):
                        fresh=[v for v in rest if v>=n]
                        if fresh!=list(range(n,n+len(fresh))):continue
                        p=(a,b)+rest;h=[s.copy() for s in G]+[set() for _ in fresh]
                        for u,v in zip(p,p[1:]+p[:1]):h[u].add(v);h[v].add(u)
                        if h==G or max(map(len,h))>3:continue
                        m=[sum(1<<j for j in s) for s in h]
                        if any(findcycle(m,L) for L in (4,8)):continue
                        typ=next(t for t in TEMPLATES if iso(h,rows(t)))
                        counts[code,typ]+=1
    return counts


def quotient_check():
    short={3,4,5,8,16}
    D={}
    for k in TEMPLATES:
        g=graph6(k);p=[i for i,s in enumerate(g) if s.bit_count()==2]
        D[k]={pair:set(map(len,path_list(g,set(range(len(g))),*pair))) for pair in combinations(p,2)}
        # A residual loop may neither repeat an existing edge nor close a
        # dyadic cycle or a short odd cycle outside the supposed component.
        assert all(g[x]>>y&1 or short&S for (x,y),S in D[k].items())
    def potential(S,Y):return all(a+b not in short for a in S for b in Y)
    allpairs=[(k,P,S) for k,w in D.items() for P,S in w.items()]
    assert all(not potential({1},S) for _,_,S in allpairs)
    for k,A in D.items():
        p=sorted({v for P in A for v in P})
        for split in product(range(2),repeat=len(p)):
            if split[0]:continue
            labels=dict(zip(p,split));internal=[(P,S) for P,S in A.items() if labels[P[0]]==labels[P[1]]]
            if any(not any(potential(S,Y) for _,_,Y in allpairs) for P,S in internal):continue
            assert k=='G@PLSg' and set(P for P,S in internal)=={(0,1),(2,3)}
            assert len(set(split))==2
            candidates=[[ (name,px) for name,pair,Y in allpairs if potential(S,Y) for px in (pair,pair[::-1])] for P,S in internal]
            for choices in product(*candidates):
                h=rows(k)
                for ((x,y),_), (typ,(u,v)) in zip(internal,choices):
                    off=len(h);g=rows(typ);h.extend([{off+j for j in r} for r in g])
                    for s,t in ((x,off+u),(y,off+v)):h[s].add(t);h[t].add(s)
                m=[sum(1<<v for v in row) for row in h];assert findcycle(m,16) is not None
    return True


if __name__=='__main__':
    assert __debug__
    print('legal single-cycle extension counts',dict(extension_check()))
    print('simplified quotient degree at least three',quotient_check())
