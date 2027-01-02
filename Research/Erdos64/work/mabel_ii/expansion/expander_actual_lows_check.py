"""Checks for the actual-low wave, weighted barrier ledger and tripod.

Run python -B expander_actual_lows_check.py. Only finite identities tested.
"""
from itertools import combinations
from random import Random

import networkx as nx


def rank(rows):
    base={}
    for a in rows:
        x=set(a)
        while x:
            p=max(x)
            if p in base:
                x.symmetric_difference_update(base[p])
            else:
                base[p]=x
                break
    return len(base)


def mixed():
    # A single rank charge on unions of disjoint edge waves, with common
    # sites possible. Random subfamilies of a fundamental basis.
    rng=Random(69023)
    controls=0
    for n in range(5,14):
        for _ in range(50):
            X=nx.cycle_graph(n)
            for a,b in combinations(range(n),2):
                if rng.randrange(5)==0:
                    X.add_edge(a,b)
            edges={tuple(sorted(e)) for e in X.edges}
            colors={e:rng.randrange(6) for e in edges}
            J={e for e in edges if colors[e] in (1,3,5)}
            C=nx.Graph()
            C.add_edges_from(J)
            pieces=nx.number_connected_components(C)
            shared={x for e in J for x in e} & {x for e in edges-J for x in e}
            cycles=nx.cycle_basis(X)
            used=cycles[:rng.randrange(len(cycles)+1)]
            tau=len(cycles)-len(used)
            rows=[]
            for cycle in used:
                row=set()
                for u,v in zip(cycle,cycle[1:]+cycle[:1]):
                    if tuple(sorted((u,v))) in J:
                        row.symmetric_difference_update([u,v])
                rows.append(row)
            assert len(shared)<=2*(rank(rows)+pieces+tau)
            assert set().union(*rows)<=shared
            controls+=1
    return controls


def retire():
    rng=Random(89391)
    checks=repeated=0
    for _ in range(32):
        paid=set()
        active=set()
        issued=set()
        records=[]
        budget=0
        weighted=0
        for j in range(48):
            g=rng.randrange(64,192)
            m=g*rng.randrange(2,8)
            fresh=rng.randrange(0,min(len(active),m//4)+1)
            taken=set(rng.sample(sorted(active),fresh))
            repeated+=len(taken&issued)
            new=set(range(budget,budget+m//4-fresh))
            budget+=len(new)
            V=taken|new
            assert not new&issued
            old=len(paid)-len(active)
            paid.update(new)
            # These sites can include a previously paid or retired one.
            Z=set(rng.sample(sorted((issued|active)-V),
                     min(len((issued|active)-V),2*m//g)))
            Z.update(range(10**7+100*j,10**7+100*j+m//g))
            active=(active-V)|Z
            issued.update(V)
            records.append((V,Z))
            weighted+=m/g
            assert len(paid)-len(active)>=old+m/8
            assert len(active)<=3*weighted
            # Every missing blocker belongs to a strictly later release.
            later=set()
            for v,z in records[::-1]:
                assert z-active<=later
                later.update(v)
            checks+=1
    return checks,repeated


def tripod():
    count=0
    for r in range(1,15):
        s=100*r+1
        for a in range(1,r+1):
            for b in range(1,r+1):
                for c in range(1,r+1):
                    assert ((a+b)+(b+c)-(a+c))%s==2*b
                    count+=1
    return count


if __name__=="__main__":
    print("combined mixed-rank controls",mixed())
    print("weighted release rounds and repeated hits",*retire())
    print("tripod charges",tripod())
