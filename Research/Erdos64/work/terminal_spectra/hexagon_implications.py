"""Short Boolean contradictions for Heawood covers, including punctured translates."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from heawood_rectangles import configurations
from puncture_orbits import representatives,rect_visits

HERE=Path(__file__).resolve().parent


def base_edges(w):
    return frozenset(tuple(sorted(e)) for e in zip(w,w[1:]+w[:1]))


def shortest(adj,u,v):
    pred={u:None}
    queue=[u]
    for a in queue:
        for b in sorted(adj[a]):
            if b not in pred:
                pred[b]=a
                queue.append(b)
    if v not in pred:
        return []
    path=[v]
    while path[-1]!=u:
        path.append(pred[path[-1]])
    return path[::-1]


def prepare(data,D,degree):
    cycles=data['cycles']
    six={i:base_edges(c) for i,c in enumerate(cycles) if len(c)==6}
    eight={base_edges(c):c for c in cycles if len(c)==8}
    adj={i:set() for i in range(-28,29) if i}
    positive=[]
    negative=[]
    for i,j in combinations(six,2):
        U=six[i]^six[j]
        if U in eight and sum(v in eight[U] for v in D)<degree:
            # The common two-edge path must be traversed twice in opposite
            # directions; the two complementary simple paths close the eight.
            overlap=six[i]&six[j]
            assert len(overlap)==2 and len(set.union(*(set(e) for e in overlap)))==3
            adj[-i-1].add(j+1)
            adj[-j-1].add(i+1)
            positive.append((i,j))
    for pair,opts in rect_visits(data).items():
        if min(sum(m[v] for v in D) for m in opts)<degree:
            i,j=pair
            adj[i+1].add(-j-1)
            adj[j+1].add(-i-1)
            negative.append(pair)
    paths=[(shortest(adj,i,-i),shortest(adj,-i,i)) for i in range(1,29)]
    proofs=[p for p in paths if all(p)]
    return dict(positive=positive,negative=negative,
                contradiction=min(proofs,key=lambda p:sum(map(len,p))) if proofs else None)


def main():
    d=configurations()
    report={}
    for deg in (3,4,5,6,7,9):
        records=[dict(marks=D,**prepare(d,D,deg)) for D in representatives()]
        report[deg]=records
        print(deg,[(r['marks'],bool(r['contradiction'])) for r in records if not r['contradiction']],
              'solved',sum(bool(r['contradiction']) for r in records))
    base=prepare(d,(),1)
    print('base',base['contradiction'])
    (HERE/'hexagon_implications.json').write_text(json.dumps(dict(base=base,bounds=report),
        separators=(',',':'))+'\n')


if __name__=='__main__':
    main()
