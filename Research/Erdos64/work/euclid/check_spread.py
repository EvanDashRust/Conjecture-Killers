"""Five-leaf proof with genuine interval savings and finite checks on small hosts."""
from itertools import combinations
from random import Random
from collections import Counter

import networkx as nx

out=Counter()
rng=Random(649354)


def check(groups, k):
    groups = sorted(groups,key=lambda it:it[2])
    used = 0
    while groups:
        l,x,r,z = groups[0]
        used+=1
        assert used<=k
        same=[t for t in groups if t[-1]==z]
        assert len(same)<=k+2
        swept=[t for t in groups if t[0]<=r and t[-1]!=z]
        assert len({t[-1] for t in swept}) == len(swept)
        for sign in (-1,1):
            if sign==-1:
                wings=sorted((a,b) for a,b,c,o in swept if b<r-k)
            else:
                wings=sorted((-c,-b) for a,b,c,o in swept if b>r+k)
            assert all(b<c for (a,b),(c,d) in zip(wings,wings[1:]))
            assert len(wings)<=k
            out['outside_tips']+=len(wings)
        assert len(swept)<=4*k+1
        groups=[t for t in groups if t[0]>r and t[-1]!=z]
        out['groups']+=len(same)+len(swept)


# A physical path with one private five-contact tree. All tree legs are
# realized by graph paths; some trees are nested. Test actual longestness.
def make(n, nests):
    # Hierarchical shells with consecutive left and right half spans.
    g=nx.Graph()
    groups=[]
    root=list(range(60*n+1))
    nx.add_path(g,root)
    last=root[-1]+1
    for i in range(n):
        a=20*i
        b=60*n-20*i if nests else a+18
        tips=[a,a+3,a+6,b-3,b]
        H=nx.Graph()
        # Terminals as leaves along a private spine saving 2 at each gap.
        # Distances between consecutive leaves equal their spans.
        spine=[last]
        last+=1
        for x,y in zip(tips,tips[1:]):
            L=y-x-2
            spine.append(last+L-1)
            nx.add_path(H,[spine[-2]]+list(range(last,last+L)))
            last+=L
        H.add_edges_from(zip(spine,tips))
        for x,y in combinations(tips,2):
            assert nx.shortest_path_length(H,x,y) <= y-x
        g=nx.compose(g,H)
        groups.append((a,a+6,b,i))
    # Suppress only bivalents, keeping separate chains at identical ends.
    keep={v for v in g if g.degree(v)!=2}|{0,root[-1]}
    adj={v:[] for v in keep}
    for a in keep:
        for b in g[a]:
            p,h,d=a,b,1
            while h not in keep:
                w,=set(g[h])-{p}
                p,h,d=h,w,d+1
            adj[a].append((h,d))
    all_prices=set()
    def visit(u,used,c):
        if u==root[-1]:
            all_prices.add(c)
            return
        for v,t in adj[u]:
            if v not in used: visit(v,used|{v},c+t)
    visit(0,{0},0)
    if max(all_prices)==root[-1]:
        k=max(all_prices)-min(all_prices)
        check(groups,k)
        out['literal']+=1
        out['menus']+=len(all_prices)


for n in range(1,4):
    make(n,False)
    if n<4:
        make(n,True)

# Wider pure ordering controls. Deliberately test only the abstract
# hypotheses used when an earliest right cut stabs multiple tree groups.
for k in range(2,90):
    n = rng.randint(1,k)
    arr=[(i*10, i*10+4, 100*k-i*10, i) for i in range(n)]
    check(arr,k)
    check([(-r,-x,-l,o) for l,x,r,o in arr],k)

for g in nx.graph_atlas_g():
    if len(g)<3 or not nx.is_connected(g):
        continue
    if any(len(c) in (4,8) for c in nx.simple_cycles(g)):
        continue
    z=sum(g.degree(v)<3 for v in g)
    for x,y in combinations(g,2):
        lens={len(p)-1 for p in nx.all_simple_paths(g,x,y)}
        k=max(lens)-min(lens)
        assert max(lens)<=128*(k+1)**2+5*z
        out['pairs']+=1
print(dict(sorted(out.items())))
