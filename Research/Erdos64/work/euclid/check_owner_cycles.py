"""Independent exhaustive verification of a SAT-found ordering."""
from collections import Counter
import networkx as nx
from check_paired_rectangles import switches

ORDER=[0,3,5,17,20,18,13,7,19,14,6,24,15,16,26,25,4,2,8,23,11,9,10,12,21,22,1]
R=[(3*a+b,9+3*x+(a*x+b)%3) for a in range(3) for b in range(3) for x in range(3)]
G=nx.Graph(R)
assert sorted(ORDER)==list(range(27))
basis=nx.cycle_basis(G)
assert len(basis)==len(R)-len(G)+1==10
sets=[set()]
for C in basis:
    S={R.index(tuple(sorted(e))) for e in zip(C,C[1:]+C[:1])}
    sets.extend([T^S for T in sets])
assert len(set(map(frozenset,sets)))==1024
counts=Counter()
joins=Counter()
for T in sets[1:]:
    positions=[i for i in ORDER if i in T]
    E=[R[i] for i in positions]
    assert set(Counter(t for edge in E for t in edge).values())=={2}
    H=nx.Graph()
    for j in range(len(E)):
        H.add_edge(2*j+1,(2*j+2)%(2*len(E)))
    for side in (0,1):
        for i,e in enumerate(E):
            for j,f in enumerate(E[:i]):
                if e[side]==f[side]:
                    H.add_edge(2*i+side,2*j+side)
    passes=nx.is_connected(H)
    assert passes==(len(switches(E))==1)
    counts[len(E)]+=1
    if passes:
        joins[len(E)]+=1
        if len(E)==10 and joins[10]==1:
            print("ten",positions)
assert min(joins)==10 and sum(joins.values())==62
print("eligible",sorted(counts.items()))
print("reconnected",sorted(joins.items()))
