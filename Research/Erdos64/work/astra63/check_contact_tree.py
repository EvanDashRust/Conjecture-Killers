"""Finite checks of contact_tree. NetworkX is required for the small blocks."""
from itertools import product,combinations
from collections import Counter
from random import Random
import networkx as nx

counts=Counter()
state=Random(18113)
for n in range(1,10):
    possible=0
    for w in product("FG",repeat=n):
        if any(a==b=="F" for a,b in zip(w,w[1:])):
            continue
        if any(a==b=="G" for a,b in zip(w,w[2:])):
            continue
        possible+=1
    assert (possible>0)==(n<=4)
    counts["words"]+=2**n


def legal(B,colors):
    for i,S in colors.items():
        for j,T in colors.items():
            if i==j or not S&T:
                continue
            if set(B[i]) & set(B[j]):
                return False
    return True


for B in nx.graph_atlas_g():
    if len(B)<3 or not nx.is_biconnected(B):
        continue
    if any(len(set(B[x]) & set(B[y]))>=2 for x,y in combinations(B,2)):
        continue
    counts["blocks"]+=1
    prices={frozenset((i,j)):{(len(p)-1)%11 for p in nx.all_simple_paths(B,i,j)}
            for i,j in combinations(B,2)}
    for _ in range(350):
        colors={i:({state.randrange(4)} if B.degree(i)==2 or state.randrange(2) else set()) for i in B}
        if state.randrange(2):
            colors[state.choice(list(B))].add(state.randrange(4))
        if len(set.union(*colors.values()))<2 or not legal(B,colors):
            continue
        pairs=[(i,j) for i,j in combinations(B,2) if colors[i] and colors[j]
               and len(colors[i]|colors[j])>=2]
        if not pairs:
            continue
        counts["admissible patterns"]+=1
        assert any(len(prices[frozenset((i,j))])>=2 for i,j in pairs)

for g in range(11,82):
    for a in range(g):
        # Three ordered contacts cannot all be at gap 2.
        assert ((a+2)+(a+2)-2*a)%g != 2
        for through in (3,4):
            assert through%g!=2
            assert 2*through%g!=2
            assert through%g!=(through+2)%g
            counts["leaf cases"]+=1
    for w in range(1,6):
        assert 2*w%g!=0
        for j in range(1,w):
            assert j%g!=(2*w-j)%g
            counts["parallel approaches"]+=1

for n in range(2,14):
    for T in nx.nonisomorphic_trees(n):
        path=nx.diameter(T)
        for v,dist in nx.all_pairs_shortest_path_length(T):
            if max(dist.values())==path:
                assert T.degree(v)==1
                parent=next(iter(T[v]))
                if T.degree(parent)>=3:
                    assert any(w!=v and T.degree(w)==1 for w in T[parent])
                counts["peripheral leaves"]+=1
for k,v in sorted(counts.items()):
    print(k,v)
