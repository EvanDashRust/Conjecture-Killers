"""Small finite interfaces for the prescribed-edge and cycle proofs."""

from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def edges(row):
    return list(zip(row,row[1:]+row[:1]))


def key(a,b):
    return (min(a,b),max(a,b))


def eset(row):
    return {key(*e) for e in edges(row)}


def actual_trials(C,D,marked,rng,stats):
    slots=[]
    seen=set()
    choices=edges(C)
    rng.shuffle(choices)
    for a,b in choices:
        if not (a in seen or b in seen):
            slots.append(key(a,b))
            seen.update((a,b))
    if marked in eset(C):
        keep=[e for e in slots if e != marked]
        row=C
        stats["already on cycle"]+=1
    else:
        i=next(i for i,e in enumerate(edges(D)) if key(*e)==marked)
        line=D[i:]+D[:i]
        after=next(j for j in range(1,len(line)) if line[j] in C)
        before=next(j for j in range(len(line)+1)
                    if line[-j%len(line)] in C)
        arc=(line[-before:] if before else [])+line[:after+1]
        x,y=arc[0],arc[-1]
        assert x!=y and set(arc[1:-1]).isdisjoint(C)
        i=C.index(y)
        R=C[i:]+C[:i]
        j=R.index(x)
        rows=[arc+R[1:j],arc+R[:j:-1]]
        allowed=[e for e in slots if x not in e and y not in e]
        valid=[[e for e in allowed if e in eset(row)] for row in rows]
        assert sum(map(len,valid))==len(allowed)
        row,keep=max(zip(rows,valid),key=lambda pair:len(pair[1]))
        assert len(keep)*2>=len(slots)-2
        stats["proper return"]+=1
    # Give each protected edge one alternate replacing just that edge
    # by a two-edge private path. Test every subset without rebuilding
    # the outside pieces of the cycle.
    for mask in range(1<<len(keep)):
        changed=[]
        for a,b in edges(row):
            changed.append(a)
            e=key(a,b)
            if e in keep and mask&(1<<keep.index(e)):
                changed.append(-1-keep.index(e))
        assert len(changed)>=3 and len(changed)==len(set(changed))
        assert marked in eset(changed)
        assert len(changed)==len(row)+mask.bit_count()
        stats["simple choices"]+=1


def transfer():
    rng=Random(9948723)
    stats=Counter()
    for G in nx.graph_atlas_g():
        if not (3<=len(G)<=6 and nx.is_biconnected(G)):
            continue
        rows=list(nx.simple_cycles(G))
        for _ in range(72):
            C=rng.choice(rows)
            D=rng.choice(rows)
            if eset(C)&eset(D):
                actual_trials(C,D,rng.choice(sorted(eset(D))),rng,stats)
    for size in range(12,27):
        for _ in range(40):
            C=list(range(size))
            a,b=sorted(rng.sample(range(size),2))
            if b-a+1==size:
                continue
            D=C[a:b+1]+list(range(size,size+3))
            actual_trials(C,D,(size,size+1),rng,stats)
    print("Specified returns",dict(stats))


def incidence_rank():
    stats=Counter()
    for G in nx.graph_atlas_g():
        if not (3<=len(G)<=6 and nx.is_biconnected(G)):
            continue
        rows=list(nx.simple_cycles(G))
        masks=list(map(eset,rows))
        E=sorted({key(a,b) for a,b in G.edges})
        for T in range(2,7):
            comp=nx.utils.UnionFind(E)
            for group in masks:
                if len(group)<=T:
                    comp.union(*group)
            parts=list(comp.to_sets())
            coord=[]
            for v in G:
                touched=[{e for e in c if v in e} for c in parts]
                touched=[c for c in touched if c]
                if len(touched)>1:
                    coord.extend(touched)
            if not coord:
                continue
            codes=[sum(((len(c&group)%2)<<i) for i,c in enumerate(coord))
                   for group in masks]
            assert all(code==0 for code,g in zip(codes,masks) if len(g)<=T)
            active=set()
            pivots={}
            for r,(code,group) in enumerate(zip(codes,masks)):
                while code:
                    i=code.bit_length()-1
                    if i not in pivots:
                        pivots[i]=code
                        active.update(group)
                        break
                    code ^= pivots[i]
            assert all(c&active for c in coord)
            assert len(coord)<=2*len(active)
            stats["incidence tests"]+=1
            stats["nonzero coordinates"]+=len(coord)
    print("Small class accounting",dict(stats))


def moving_prefixes():
    rng=Random(29774)
    counts=Counter()
    for n in range(3,26):
        for _ in range(80):
            row=list(range(n))
            first,second=sorted(rng.sample(row,2))
            available={x for x in row if rng.randrange(3)==0}
            available.update((first,second))
            choices=[]
            for a,b in edges(row):
                if a not in {first,second} and b not in {first,second}:
                    if not any(set(slot)&{a,b} for slot in choices):
                        choices.append((a,b))
            P=row[first:second+1]
            Q=row[second:]+row[:first+1]
            A=sum(a in P and b in P for a,b in choices)
            B=sum(a in Q and b in Q for a,b in choices)
            assert A+B==len(choices)
            assert max(A,B)*2>=len(choices)
            counts["two contacts"]+=1
            counts["extra block visits"]+=len(available)-2
    print("Two-arc selection",dict(counts))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    transfer()
    incidence_rank()
    moving_prefixes()
