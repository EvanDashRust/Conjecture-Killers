from pole_covers import graph6, LIB,bits
from quotient_network import path_list
from itertools import combinations
g=graph6(LIB['A7']);V=set(range(7))
for e in [(u,v) for u,row in enumerate(g) for v in bits(row) if u<v]:
    best=[]
    for s,z in combinations(range(3),2):
        ps=path_list(g,V,s,z);score=-99
        for sub in range(1,1<<len(ps)):
            h={};ls=set();valid=True
            for i,p in enumerate(ps):
                if not sub>>i&1:continue
                k=0;ls.add(len(p))
                for j,x in enumerate(p):
                    if j:k+=int((p[j-1],x)==e)-int((x,p[j-1])==e)
                    if x in h and h[x]!=k:valid=False;break
                    h[x]=k
                if not valid:break
            if valid and all(b-a<=4 for a,b in zip(sorted(ls),sorted(ls)[1:])):score=max(score,max(ls)-2*min(ls))
        best.append(score)
    print(e,best,sum(best))
