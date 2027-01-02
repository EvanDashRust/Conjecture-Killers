"""Independent ambient-cycle test and a finite check on the order pruning."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def atlas(cnt):
    for Y in nx.graph_atlas_g():
        if not 4<=len(Y)<=6 or not nx.is_biconnected(Y):
            continue
        for a,b in combinations(Y,2):
            paths=list(nx.all_simple_paths(Y,a,b))
            P=max(map(len,paths))-1
            for x,y in combinations(set(Y)-{a,b},2):
                if any(x in p and y in p for p in paths):
                    continue
                X=Y.copy()
                ext=list(range(10,10+2*P+2))
                nx.add_path(X,[a]+ext+[b])
                routes=list(nx.all_simple_paths(X,x,y))
                closed=0
                for u,v in combinations(routes,2):
                    if set(u[1:-1])&set(v[1:-1]):
                        continue
                    assert not (set(u)|set(v))&set(ext)
                    assert len(u)+len(v)-2<=2*P
                    closed+=1
                assert closed>0
                cnt["incompatible pairs"]+=1
                cnt["ambient cycles"]+=closed
                # A missing open incidence can invalidate confinement.
                X.add_edge(x,ext[0])
                routes=list(nx.all_simple_paths(X,x,y))
                if any(not set(u[1:-1])&set(v[1:-1]) and len(u)+len(v)-2>2*P
                       for u,v in combinations(routes,2)):
                    cnt["lost-star failures"]+=1


def toy(rng,cnt):
    kids=[[]]
    p=[350]
    for i,lst in enumerate(kids):
        if p[i]<15:
            continue
        for price in [rng.randint(1,p[i]//2) for _ in range(rng.randint(0,2))]+[
                rng.randint(p[i]//2+1,p[i]-1) for _ in range(rng.randint(0,2))]:
            lst.append(len(p))
            kids.append([])
            p.append(price)
    weights=[rng.randint(1,16) for _ in p]
    mass=weights.copy()
    M=2
    for v in reversed(range(len(p))):
        mass[v]+=sum(mass[w] for w in kids[v])
        large=[mass[w] for w in kids[v] if p[w]*2>p[v]]
        if len(large)==2:
            M=max(M,min(large))
    retained=[0]
    bill=0
    for v in retained:
        stay=[w for w in kids[v] if mass[w]>M]
        assert sum(2*p[w]>p[v] for w in stay)<=1
        retained.extend(stay)
        bill+=weights[v]+sum(mass[w] for w in kids[v] if w not in stay)
    assert bill==mass[0] and bill<=len(retained)*(16+4*M)
    cnt["forests"]+=1
    cnt["ordinary nodes"]+=len(p)


if __name__=="__main__":
    cnt=Counter()
    atlas(cnt)
    rng=Random(64273)
    for _ in range(500):
        toy(rng,cnt)
    print(sorted(cnt.items()))
