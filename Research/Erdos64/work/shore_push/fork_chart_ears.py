"""Test physical ears at every spare incidence of a compulsory three-lane chart."""
from itertools import combinations, product


def paths(graph,s,t):
    def walk(v,seen,h):
        if v==t:
            yield seen,h
            return
        for w in graph[v]:
            if not seen>>w&1:
                yield from walk(w,seen | (1<<w),h+1)
    return list(walk(s,1<<s,0))


def chart(lanes):
    graph=[set() for _ in range(6)]
    def edge(u,v):
        graph[u].add(v)
        graph[v].add(u)
    for u,v in ((0,2),(0,3),(1,4),(1,5)):
        edge(u,v)
    for (start,end),k in zip(((2,5),(3,5),(3,4)),lanes):
        u=start
        for _ in range(k-1):
            w=len(graph)
            graph.append(set())
            edge(u,w)
            u=w
        edge(u,end)
    return graph


def dyadic(k):
    return k>=4 and k&(k-1)==0


def addable_ears(graph,allowed,nmax):
    spare=[v for v in range(2,len(graph)) if len(graph[v])==2]
    ends=[{u:paths(graph,t,u) for u in spare} for t in (0,1)]
    possible={}
    for u,v in combinations(spare,2):
        rims={h for _,h in paths(graph,u,v)}
        segments={i+j for x,y in ((u,v),(v,u)) for p,i in ends[0][x]
                  for q,j in ends[1][y] if not p&q}
        lengths=[h for h in range(1,nmax-len(graph)+2)
                 if (h>1 or v not in graph[u]) and
                 not any(dyadic(h+r) for r in rims) and
                 all(h+r in allowed for r in segments)]
        if lengths:
            possible[u,v]=lengths
    return spare, possible


def clean_menus(d,delta):
    b=2*d+delta
    shifts={h for i in range((delta+1)//2) for h in range(6*i+5,8*i+7)}
    def compatible(x,y):
        return all(not dyadic(x+y+h) for h in shifts)
    candidates={x for x in range(d,b+1) if all(compatible(x,y) for y in (d,b,x))}
    if d not in candidates or b not in candidates:
        return []
    def extend(keep,possible,excluded):
        if not possible and not excluded:
            yield keep
        while possible:
            item=possible.pop()
            yield from extend(keep|{item},{x for x in possible if compatible(x,item)},
                              {x for x in excluded if compatible(x,item)})
            excluded.add(item)
    return list(extend({d,b},candidates-{d,b},set()))


def test(d,delta):
    b=2*d+delta
    maxorder=5
    while (maxorder-4)**4<=(b-3)**5:
        maxorder+=1
    maxorder-=maxorder%2
    trials=0
    viable=[]
    for menu in clean_menus(d,delta):
        for x,y,z in product(sorted(menu),repeat=3):
            if x>z or x+y+z-4 not in menu:
                continue
            lanes=(x-2,y-2,z-2)
            g=chart(lanes)
            if len(g)>maxorder:
                continue
            if any(dyadic(x) for x in (lanes[0]+lanes[1]+2,lanes[1]+lanes[2]+2,
                                        lanes[0]+lanes[2]+4)):
                continue
            trials+=1
            spare,ears=addable_ears(g,menu,maxorder)
            unmatched=[u for u in spare if not any(u in pair for pair in ears)]
            if not unmatched:
                viable.append((sorted(menu),lanes,len(ears)))
    print((d,b,maxorder,trials,viable),flush=True)


if __name__=="__main__":
    for d,delta in ((7,3),(7,4),(8,4),(8,8)):
        test(d,delta)
