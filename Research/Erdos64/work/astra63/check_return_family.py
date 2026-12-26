"""A finite lower bound on physical return records through a five-edge cut."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from check_parity_caps import (SEED, graph, systems, matchings,
    possible_by_exterior, cycles, power)

# These four caps attach labels 1, 9, 5, 6 in that order at sites 1 through 4.
# The third is the example for changing an inside pairing.
EIGHT=[
 [(1,4),(1,5),(2,5),(2,6),(3,7),(3,8),(4,6),(5,7),(6,8),(7,8)],
 [(1,4),(1,5),(2,6),(2,7),(3,5),(3,8),(4,8),(5,6),(6,7),(7,8)],
 [(2,3),(1,5),(4,8),(5,7),(2,5),(6,8),(7,8),(1,6),(4,7),(3,6)],
 [(1,5),(1,6),(2,3),(2,7),(3,8),(4,7),(4,8),(5,6),(5,7),(6,8)]]
SIX=[(1,2),(2,3),(3,1),(3,4),(4,5),(5,6),(6,4)]
PORTS=(1,5,6,8,9)
ID={x:x for x in PORTS}
REFLECT={1:1,5:6,6:5,8:9,9:8}
K=graph(9,SEED+[(3,8),(8,9),(9,4)])
old=possible_by_exterior(systems(K,ID))


def cases(g,f):
    d=Counter(f.values())
    assert len(f)==4 and all(len(g[v])+d[v]==3 or
            (len(g)==1 and len(g[v])+d[v]==4) for v in g)
    reach=[next(iter(g))]
    for v in reach:
        reach.extend(g[v]-set(reach))
    assert len(reach)==len(g)
    assert not any(map(power,cycles(g)))
    new=possible_by_exterior(systems(g,f))
    return {(Q,w) for Q,prices in new.items() for w in prices-old.get(Q,set())}


def family():
    allcaps=[]
    for i,es in enumerate(EIGHT):
        for phi in (ID,REFLECT):
            f={phi[x]:v for x,v in [(1,1),(9,2),(5,3),(6,4)]}
            bad=cases(graph(8,es),f)
            assert all(len(Q)==1 for Q,w in bad)
            if phi is ID:
                print('eight-site cap',i+1, 'missing',*(str(Q[0][0])+str(Q[0][1])+'-'+str(w)
                      for Q,w in sorted(bad)))
            allcaps.append(bad)
    for phi in (ID,REFLECT):
        f={phi[x]:v for x,v in [(1,1),(6,2),(8,5),(9,6)]}
        allcaps.append(cases(graph(6,SIX),f))
    # Every two exterior ends are distinct and nonadjacent in a
    # dyadic-free host: equality or adjacency would already close a cycle.
    for e in combinations(PORTS,2):
        for j in (2,3):
            assert any(power(j+w) for w in old[(e,)])
    for S in combinations(PORTS,4):
        allcaps.append(cases(graph(1,[]),{x:1 for x in S}))
        for P in matchings(S):
            allcaps.append({((e,),-1) for e in P}|{(Q,-2) for Q in matchings(S) if Q!=P})
            allcaps.append(cases(graph(2,[(1,2)]),{x:i+1 for i,p in enumerate(P) for x in p}))
    assert len(allcaps)==45
    assert all(-2<=w<=4 for cap in allcaps for Q,w in cap)
    assert max(max(s) for s in old.values())<=8
    return allcaps


def minimum(caps,kind):
    records=defaultdict(int)
    for j,cap in enumerate(caps):
        for Q,w in cap:
            if kind=='subtraction':
                records[Q,w]|=1<<j
            elif kind=='matching':
                records[Q]|=1<<j
            else:
                # All D>128 give the same incidence pattern as D=128.
                # The old prices are at most 8, and new ones in [-2,4].
                for D in (4,8,16,32,64,128):
                    t=D-w
                    if t>=2*len(Q) and not any(power(t+d) for d in old.get(Q,())):
                        records[Q,t]|=1<<j
    masks=sorted(set(records.values()))
    active=[m for m in masks if not any(m!=z and m|z==z for z in masks)]
    use=[[m for m in active if m>>i&1] for i in range(len(caps))]
    @cache
    def solve(left):
        if not left:return 0
        i=min((i for i in range(len(caps)) if left>>i&1),key=lambda i:len(use[i]))
        return 1+min(solve(left&~m) for m in use[i])
    answer=solve((1<<len(caps))-1)
    print(kind,'representatives',len(records),'undominated',len(active),
          'minimum',answer,'states',solve.cache_info().currsize)
    return answer


if __name__=='__main__':
    assert __debug__
    caps=family()
    print('caps',len(caps))
    assert minimum(caps,'subtraction')==12
    assert minimum(caps,'price')==10
    assert minimum(caps,'matching')==6
    print('PASS. Necessary records, without simultaneous realizability.')
