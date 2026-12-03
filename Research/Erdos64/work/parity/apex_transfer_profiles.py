"""Test bipartite second routing for each boundary transfer cycle pattern."""
from itertools import combinations
from collections import Counter
import sys
def partitions(n,start=4):
    yield (1,)*n
    for q in range(start,n+1):
        for rem in partitions(n-q,q):yield (q,)+rem
def build(parts):
    n=sum(parts);S=[];i=1
    for q in parts:
        if q==1:S.append((0,i))
        else:S.extend(tuple(sorted((i+j,i+(j+1)%q))) for j in range(q))
        i+=q
    vertices=range(1,n+1);V=range(n+1)
    # Real unit terminal labels always occur; forbidden nonunits are pairs
    # at distance two in S (XOR of two S edges).
    adj=[set() for i in V]
    for a,b in S:adj[a].add(b);adj[b].add(a)
    W={e for e in combinations(V,2) if e[0]==0 or not adj[e[0]]&adj[e[1]]}
    tris=[[(a,b),(a,c),(b,c)]for a,b,c in combinations(V,3)if {(a,b),(a,c),(b,c)}<=W]
    return n,S,W,tris
def valid(parts):
    n,S,W,tri=build(parts)
    for h in range(1,min(n,5)+1):
        for I in combinations(range(1,n+1),h):
            I=set(I);cross=lambda e:len(I.intersection(e))==1
            D=h+sum(map(cross,S))
            if D>5:continue
            G={e:set()for e in W if cross(e)}
            for T in tri:
                act=[e for e in T if e in G]
                if act:a,b=act;G[a].add(b);G[b].add(a)
            comp={};color={}
            for root in G:
                if root in color:continue
                comp[root]=root;color[root]=0;q=[root]
                for x in q:
                    for y in G[x]:
                        if y in color:continue
                        comp[y]=root;color[y]=color[x]^1;q.append(y)
            if any(color[a]==color[b] for a,N in G.items()for b in N):continue
            if D<=3:return I,None
            for i,j in combinations(I,2):
                a=(0,i);b=(0,j)
                if comp[a]!=comp[b]or color[a]!=color[b]:return I,(i,j)
    return None
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        res={p:valid(p)for p in partitions(n)}
        print(n,'eliminated',[p for p,x in res.items()if x],'remaining',[p for p,x in res.items()if not x],flush=True)
