"""Exact small cases for a physical hexagon tree with private triangular, pentagonal or heptagonal caps."""
from itertools import combinations_with_replacement, product
from collections import Counter
import json
import networkx as nx


def lengths(tree,caps):
    # A nonempty connected hex subtree may use each incident private cap independently.
    menus={size for group in caps for size in group}
    for mask in range(1,1<<len(tree)):
        sites=[i for i in tree if mask>>i&1]
        if not nx.is_connected(tree.subgraph(sites)):
            continue
        sums={2+4*len(sites)}
        for i in sites:
            for q in caps[i]:
                sums|={s+q-2 for s in sums}
        menus|=sums
    return menus


def main():
    rows=[]
    for n in range(1,7):
        trees=[nx.empty_graph(1)] if n==1 else nx.nonisomorphic_trees(n)
        for g in trees:
            if max(dict(g.degree()).values())>3:
                continue
            kinds=[list(combinations_with_replacement((3,5,7),3-g.degree(i))) for i in range(n)]
            count=0
            bad=[]
            ceilings=Counter()
            for caps in product(*kinds):
                count+=1
                menu=lengths(g,caps)
                ds=[d for d in (4,8,16,32,64) if d in menu]
                if ds:ceilings[min(ds)]+=1
                else:bad.append(caps)
            rows.append(dict(n=n,edges=sorted(sorted(e) for e in g.edges()),count=count,
                             least_dyadic=ceilings,avoiding=bad))
    print(json.dumps(rows,separators=(',',':')))


if __name__=="__main__":
    main()
