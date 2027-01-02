"""Finite geometry and optional exact path check for the cubic-order family.

Run python -B expander_ladder_obstruction_check.py for the main receipt.
Use --exact with python-sat installed for an extra compressed-path test.
The asymptotic exclusion relies on the written incidence count.
"""
from collections import deque
from itertools import pairwise
import sys


def layout(k):
    q, G = k+1,k*(k+1)
    assert q%2==0
    length = 3*k*q
    M = 2*(k-1)*length
    hubs = [2*i*length for i in range(k)]
    rank = {v:0 for v in hubs}
    chords = []
    pivots = []
    for i,hub in enumerate(hubs):
        for side in (-1,1):
            if not 0<=i+side<k:
                continue
            interface = hub+side*length
            v = [hub if j==0 else interface if j==1
                 else (hub+side*j*q if j%2==0 else
                       interface-side*(j-1)*q) for j in range(q+1)]
            assert abs(v[-1]-v[-2])==G
            for j,p in enumerate(v):
                assert rank.setdefault(p,j)==j
            pivots.append(v)
            target = hubs[(4*i+1)%k]
            assert target!=hub
            for j in range(q-1):
                a,b = sorted((v[j],v[j+2]))
                assert b-a==2*q
                chords.extend((w,v[j+1]) for w in range(a+1,b))
                chords.append(((a+b)//2,target))
            a,b = sorted(v[-2:])
            chords.extend((w,target) for w in range(a+1,b))
    assert len(chords)==M-2*(k-1)
    assert len(chords)==len(set(tuple(sorted(e)) for e in chords))
    assert all(a not in rank and b in rank and abs(a-b)>1 for a,b in chords)
    return M,rank,pivots,chords

def inspect(k):
    M,rank,pivots,chords = layout(k)
    q,G=k+1,k*(k+1)
    hubs = sorted(x for x,r in rank.items() if r==0)
    fan = {x:y for x,y in chords if rank[y]}
    out = {x:y for x,y in chords if not rank[y]}
    assert all(b-a>=2*q for a,b in pairwise(sorted(rank)))

    # The inward-neighbor alternatives at a shared interface are
    # checked using the physical P order, without duplicating it.
    count = 0
    for v,j in rank.items():
        if j<=q-2:
            for side in (-1,1):
                if 0<=v+side<=M:
                    for step in range(1,q):
                        site = v+side*step
                        assert site in fan and site not in out
                        assert abs(j-rank[fan[site]])==1
                        count += 1
    for v in pivots:
        local = [tuple(sorted((x,fan[x]))) for x in range(*sorted(v[:2]))
                 if x in fan]
        local.sort(key=lambda p:(p[0],-p[1]))
        assert all(b>=d for (_,b),(_,d) in pairwise(local))
        a,b=sorted(v[-2:])
        assert all(l<=a<b<=u for l,u in local)
        w = v[-1] + (1 if v[-3]>v[-1] else -1)
        assert fan[w]==v[-2]
        assert 6*abs(w-fan[w])-3==6*G+3

    # Bound the diameter via distances from the first hub, charging
    # one hop per compressed edge, each of actual length at most six.
    adj=[[] for _ in range(M+1)]
    for a,b in chords:
        adj[a].append(b)
        adj[b].append(a)
    dist=[M+1]*(M+1)
    dist[0]=0
    todo=deque([0])
    while todo:
        v=todo.popleft()
        for w in (v-1,v+1,*adj[v]):
            if 0<=w<=M and dist[w]>dist[v]+1:
                dist[w]=dist[v]+1
                todo.append(w)
    assert max(dist)<=20*k.bit_length()
    return (k,M,len(chords),count,max(dist))

def constants():
    count=0
    for k in range(3,504,2):
        q=k+1
        # Long cost at most 3s/q implies s>=q/6 times k.
        for s in {0,k*q//6-1,k*q//6}:
            if 6*s < k*q:
                assert q*s < (q-1)*(q*k-3*s)
                count+=1
    for r in range(1,13):
        k=3**r
        cycle = set()
        i=0
        while i not in cycle:
            cycle.add(i)
            i=(4*i+1)%k
        assert i==0 and len(cycle)==k
    return count

if __name__=="__main__" and "--exact" not in sys.argv:
    print("k, old steps, chords, forced discharges, eccentricity in mark hops")
    for k in (3,9,27):
        print(inspect(k))
    print("flow thresholds, permutation orders",constants(),12)


def exact(k):
    # Degree two at each visited internal mark and one at the two
    # terminals. Each detached simple cycle returned by the solver
    # is blocked by its own edge set before another call.
    from pysat.solvers import Solver
    from pysat.card import CardEnc,EncType
    from pysat.formula import IDPool
    M,rank,pivots,chords=layout(k)
    edges=[(x,x+1) for x in range(M)]+chords
    pool=IDPool()
    edge=[pool.id(('e',i)) for i in range(len(edges))]
    used=[pool.id(('v',v)) for v in range(M+1)]
    incidence=[[] for _ in used]
    for e,(x,y) in zip(edge,edges):
        incidence[x].append(e)
        incidence[y].append(e)
    with Solver(name="cadical195") as sat:
        sat.add_clause(edge[M:])
        for v,I in enumerate(incidence):
            if v==0 or v==M:
                sat.add_clause([used[v]])
                sat.append_formula(CardEnc.equals(I,bound=1,vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
                continue
            sat.append_formula(CardEnc.atmost(I,bound=2,vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
            for e in I:
                sat.add_clause([-e,used[v]])
                sat.add_clause([-used[v]]+[x for x in I if x!=e])
        # Price deficit / 3 is 2s-c. The degree equations make it s
        # plus the number of unvisited marks, even before cycle cuts.
        from pysat.card import ITotalizer
        upper=2*k*(k+1)+1
        lost=[-e for e in edge[:M]]+[-u for u in used]
        with ITotalizer(lits=lost,ubound=upper,top_id=pool.top) as counting:
            sat.append_formula(counting.cnf.clauses)
            for budget in range(1,upper+1):
                while sat.solve(assumptions=[-counting.rhs[budget]]):
                    pick=set(sat.get_model())
                    adj=[[] for _ in used]
                    for e,(x,y) in zip(edge,edges):
                        if e in pick:
                            adj[x].append((y,e))
                            adj[y].append((x,e))

                    left={x for x in range(M+1) if adj[x]}
                    detached=False
                    actual=0
                    while left:
                        start=min(left)
                        comp={start}
                        todo=[start]
                        group=set()
                        while todo:
                            x=todo.pop()
                            for y,e in adj[x]:
                                group.add(e)
                                if y not in comp:
                                    comp.add(y)
                                    todo.append(y)
                        if start!=0:
                            sat.add_clause(sorted(-e for e in group))
                            detached=True
                        else:
                            assert M in comp and len(group)==len(comp)-1
                            actual=sum(6 if e<=M else 3 for e in group)
                        left-=comp
                    if not detached:
                        assert 6*M-actual==3*budget
                        return 3*budget
    raise AssertionError("missed explicit alternative")


if __name__=="__main__" and "--exact" in sys.argv:
    loss=exact(3)
    assert loss>=6
    print("k=3, m=864, exact price loss",loss)
