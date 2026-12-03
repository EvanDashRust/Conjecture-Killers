from pole_covers import graph6,LIB,bits
from quotient_network import path_list
from itertools import combinations
g=graph6(LIB['H15']);V=set(range(15));e=5,6;u,v=e
for a,b in combinations(range(3),2):
    ps=path_list(g,V,a,b);hits={}
    for p in ps:
        if u in p and v in p and abs(p.index(u)-p.index(v))==1:
            i=min(p.index(u),p.index(v));zero=sum(1<<x for x in p[:i+1]);other=sum(1<<x for x in p[i+1:])
        else: zero=sum(1<<x for x in p);other=0
        hits[zero,other]=len(p)
    best=None
    for z in range(1<<15):
        if z>>a&1:continue
        ls=sorted({j for (q,r),j in hits.items() if q&z==0 and r&~z==0})
        if not ls or any(y-x>4 for x,y in zip(ls,ls[1:])):continue
        val=(max(ls)-2*min(ls),ls)
        if not best or val>best[0]:best=val,z
    print(a,b,best)
