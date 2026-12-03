"""Lengths of two vertex-disjoint left-to-right paths on a string of cubic rungs."""
from itertools import combinations, product


def all_transfers(r, strands=2):
    assert 1 <= r <= 4
    last=[('L',i) for i in range(3)]
    adj={}
    def add(a,b):
        adj.setdefault(a,[]).append(b)
        adj.setdefault(b,[]).append(a)
    for layer in range(r):
        a,b=((0,1),(1,2),(2,0))[layer%3]
        for lane in (a,b):
            v=(layer,lane)
            add(last[lane],v)
            last[lane]=v
        add((layer,a),(layer,b))
    for i in range(3):
        add(last[i],('R',i))
    def paths(v,goal,seen):
        if v == goal:
            yield seen
            return
        for w in adj[v]:
            if w not in seen:
                yield from paths(w,goal,seen | {w})
    table={}
    for a,b in product(range(3),repeat=2):
        if strands == 1:
            table[a,b] = sorted({len(p)-1 for p in paths(('L',a),('R',b),{('L',a)})})
            continue
        ls=[('L',i) for i in range(3) if i!=a]
        rs=[('R',i) for i in range(3) if i!=b]
        lengths=set()
        for q,s in (rs,rs[::-1]):
            for pa in paths(ls[0],q,{ls[0]}):
                for pb in paths(ls[1],s,{ls[1]}):
                    if not pa & pb:
                        lengths.add(len(pa)+len(pb)-2)
        table[a,b]=sorted(lengths)
    return table


if __name__=='__main__':
    for r in range(1,5):
        print('one strand',r)
        table=all_transfers(r,1)
        for a in range(3):
            print([table[a,b] for b in range(3)])
    for r in range(1,5):
        table=all_transfers(r)
        print('rungs',r)
        for a in range(3):
            print([table[a,b] for b in range(3)])
        for target in (2,4):
            bad=[]
            pairs=list(combinations(range(3),2))
            for ls,rs in product(pairs,repeat=2):
                if not any(any(x+target in table[a,b] for x in table[a,b]) for a,b in product(ls,rs)):
                    bad.append((ls,rs))
            print('target gap',target,'bad choice sets',bad)
