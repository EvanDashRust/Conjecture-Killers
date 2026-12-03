"""Direct verification of the 50-vertex physical donor and its prescribed marked prism."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))


def bits(xs):
    return sum(1<<x for x in xs)


def rank(vectors):
    pivots={}
    for v in vectors:
        while v:
            k=v.bit_length()-1
            if k not in pivots:
                pivots[k]=v
                break
            v ^= pivots[k]
    return len(pivots)


def check_incidence(incidence,labels):
    regular=[bits(c) for c in incidence if len(c)==3]
    assert len(regular)==rank(regular)==14
    assert set(labels)==set(range(1,8))
    for c in incidence:
        if len(c)==3:
            assert reduce(xor,(labels[i] for i in c))==0
    for size in range(2,15):
        for cols in combinations(regular,size):
            assert reduce(int.__or__,cols).bit_count()>=size+3


def biconnected(V,E):
    for removed in V:
        survivors=set(V)-{removed};adj={v:set() for v in survivors}
        for a,b in E:
            if removed not in (a,b):
                adj[a].add(b); adj[b].add(a)
        seen={next(iter(survivors))};todo=list(seen)
        while todo:
            new=adj[todo.pop()] - seen
            seen.update(new);todo.extend(new)
        assert seen==survivors


def check_crossing_core(B,ports):
    H=set(B)
    for v in ports:
        hits=[s for s in H if v in s]
        assert len(hits)==2
        a,b=[next(i for i in s if i!=v) for s in hits]
        H.difference_update(hits)
        e=edge(a,b);assert e not in H;H.add(e)
    vs=set(range(34))-set(ports)
    stars={v:{e for e in H if v in e} for v in vs}
    assert all(len(s)==3 for s in stars.values())
    # Cubic girth at least four here. Any 1/2-cut extends to a nonstar
    # disconnecting 3-subset, so the equality also excludes smaller cuts.
    for triple in combinations(H,3):
        removed=set(triple)
        if removed in stars.values():continue
        s=next(iter(vs)); reached={s};todo=[s]
        while todo:
            a=todo.pop()
            for e in stars[a]-removed:
                b=e[1] if e[0]==a else e[0]
                if b not in reached:
                    reached.add(b);todo.append(b)
        assert reached==vs


def cycles(V,E):
    adj={v:set() for v in V}
    for a,b in E:
        adj[a].add(b);adj[b].add(a)
    def extend(s,p):
        z=p[-1]
        for w in adj[z]:
            if w==s and len(p)>=3 and p[1]<z:
                yield p
            elif w>s and w not in p:
                yield from extend(s,p+[w])
    for s in V:
        yield from extend(s,[s])


def validate():
    D=json.loads((HERE/'prism_donor_17.json').read_text());m=D['m'];assert m==17
    col=D['columns'];row=[[x for x,c in enumerate(col) if y in c] for y in range(m)]
    dx=[0,1,6];dy=[7,8,11]
    assert [x for x,c in enumerate(col) if len(c)!=3]==dx
    assert [y for y,r in enumerate(row) if len(r)!=3]==dy
    assert all(len(col[x])==2 and not set(col[x])&set(dy) for x in dx)
    assert all(len(row[y])==2 for y in dy)
    check_incidence(col,D['ylabels']);check_incidence(row,D['xlabels'])
    assert rank(D['xlabels'][i] for i in dx)==rank(D['ylabels'][i] for i in dy)==3
    B={edge(x,m+y) for x,c in enumerate(col) for y in c}
    P=B|{(0,1),(24,25)}
    biconnected(range(34),B)
    check_crossing_core(B,dx+[m+i for i in dy])

    # Two disjoint odd-cycle witnesses and two extra disjoint even-parity-change demands.
    walks=[[0,17,2,18,1],[24,13,30,7,25],[6,31,8,28],[6,27,10,32,9,28]]
    used=set()
    for path in walks:
        es={edge(a,b) for a,b in zip(path,path[1:])}
        assert len(es)==len(path)-1 and es<=B and not es&used
        used|=es
    assert [(p[0],p[-1],(len(p)-1)%2) for p in walks]==[(0,1,0),(24,25,0),(6,28,1),(6,28,1)]

    # Q has ring A on 34..41 and ring C on 42..49. Its exposed A0,A4
    # have two disjoint even arcs. The antipodal edge of C forces a defect.
    Q_cross={edge(base+i,base+(i+1)%8) for base in [34,42] for i in range(8)}
    Q_cross|={edge(34+i,42+j) for i,j in [(1,1),(2,6),(3,3),(5,5),(6,2),(7,7)]}
    Q=Q_cross|{(42,46)}
    biconnected(range(34,50),Q_cross)
    seam={(6,34),(28,38)}
    whole=P|Q|seam
    colors=[0]*17+[1]*17+[i%2 for i in range(8)]+[1-i%2 for i in range(8)]
    defects={e for e in whole if colors[e[0]]==colors[e[1]]}
    assert defects=={(0,1),(24,25),(42,46),(6,34)}
    assert len(whole)==75 and Counter(v for e in whole for v in e)==Counter({v:3 for v in range(50)})
    adj=[{b if a==v else a for a,b in whole if v in (a,b)} for v in range(50)]
    assert all(not adj[a]&adj[b] for a,b in whole)
    assert all(len(adj[a]&adj[b])<=1 for a,b in combinations(range(50),2))
    physical_octagon=[1,18,2,24,13,30,7,20]
    assert all(edge(a,b) in B for a,b in zip(physical_octagon,physical_octagon[1:]+physical_octagon[:1]))

    syndrome=reduce(xor,(bits(col[i]) for i in range(6)))
    assert syndrome==bits([7,8])
    active=set(range(6)); ordinary=[]
    for y,r in enumerate(row):
        hits=sorted(active&set(r))
        if y in (7,8):assert hits==[2 if y==7 else 5]
        elif hits:
            assert len(hits)==2;ordinary.append(tuple(hits))
    short,long=(0,1),(2,5);K=set(ordinary)|{short,long}
    assert K=={(0,1),(0,2),(1,2),(0,3),(1,4),(3,4),(2,5),(3,5),(4,5)}
    dyadics=[];weighted_lengths=set()
    for c in cycles(range(6),K):
        es={edge(a,b) for a,b in zip(c,c[1:]+c[:1])}
        w=2*len(c)-(short in es)+(long in es);weighted_lengths.add(w)
        if len(c)&(len(c)-1)==0:
            assert (short in es)+(long in es)==1;dyadics.append(c)
        assert w & (w-1)
    assert len(dyadics)==3
    return dict(physical_order=50,physical_edges=75,displayed_defects=4,minimum_crossing_bridges=1,
                regular_ranks=[14,14],both_full_palettes=True,C8_in_crossing=physical_octagon,
                decoded_dyadics=dyadics,weighted_cycle_lengths=sorted(weighted_lengths),
                two_sheet_order=12,proper_support_order=6)


if __name__=='__main__':print(json.dumps(validate(),indent=1))
