"""Physical checks for weighted label-distance bounds."""
from collections import Counter
from itertools import combinations, product
import random
import networkx as nx

stats=Counter()
rng=random.Random(7701)


def interval(menu):
    a=sorted(set(menu))
    start=a[0]
    result=(start,start)
    for j,b in enumerate(a):
        if j and b>a[j-1]+1:
            start=b
        if b-2*start>result[1]-2*result[0]:
            result=start,b
    return result


def menu(G,x,y):
    if x==y:
        return {0}
    return {len(p)-1 for p in nx.all_simple_paths(G,x,y)}


def check_labels(F,L):
    U=set(F)-L
    proper={}
    for x,y in combinations(sorted(L),2):
        G=F.subgraph(U|{x,y})
        A=menu(G,x,y)
        proper[x,y]=proper[y,x]=A
        W=G.subgraph(U)
        d=min(A)
        u,v=next((u,v) for u,v in product(G[x],G[y])
                 if nx.shortest_path_length(W,u,v)+2==d)
        inner=menu(W,u,v)
        assert {p+2 for p in inner}<=A
        l,r=interval(inner)
        s,t=interval(A)
        assert r-2*l<=t-2*s+2
        stats["fixed-foot restorations"]+=1
    P=max(max(v) for v in proper.values())
    blocks=list(map(set,nx.biconnected_components(F)))
    for x,y in combinations(sorted(L),2):
        Y=nx.shortest_path(F,x,y)
        visits=[i for i,v in enumerate(Y) if v in L]
        assert max(menu(F,x,y)) <= (len(L)-1)*P
        marked=0
        for lo,hi in zip(visits,visits[1:]):
            runs=[]
            for idx in range(lo,hi):
                u,v=Y[idx:idx+2]
                B=next(B for B in blocks if {u,v}<=B)
                if not runs or runs[-1][2]!=B:
                    runs.append([u,v,B])
                else:
                    runs[-1][1]=v
            intervals=[]
            live=set()
            entrance=Y[lo]
            for u,v,B in runs:
                if (L & B)-{u,v}:
                    if live:
                        intervals.append(interval(menu(F.subgraph(live),entrance,u)))
                        live=set()
                    d=nx.shortest_path_length(F.subgraph(B),u,v)
                    intervals.append((d,d))
                    entrance=v
                    marked+=1
                else:
                    live.update(B)
            if live:
                intervals.append(interval(menu(F.subgraph(live),entrance,Y[hi])))
            l=sum(a for a,b in intervals)
            r=sum(b for a,b in intervals)
            assert set(range(l,r+1))<=proper[Y[lo],Y[hi]]
            stats["proper signed intervals"]+=1
        assert marked<=len(L)
        stats["held blocks"]+=marked
        stats["geodesics using extra labels"]+=len(visits)>2


def check_rail():
    m=rng.randrange(10,60)
    G=nx.path_graph(m+1)
    t=rng.randrange(0,6)
    groups=list(range(m//(t+1)+1))
    rng.shuffle(groups)
    count=min(len(groups),rng.randrange(1,8))
    chosen=groups[:count]
    visits=[]
    for g in chosen:
        start=g*(t+1)
        lo,hi=start,min(start+t,m)
        x,y=rng.randint(lo,hi),rng.randint(lo,hi)
        if count==1 and lo==hi:
            return
        if count==1 and x==y:
            x,y=lo,hi
        visits.append((x,y))
    intervals=[]
    base=0
    for k,(x,y) in enumerate(visits):
        z=visits[(k+1)%count][0]
        assert y!=z
        a=rng.randrange(2,7)
        b=2*a+t+rng.randrange(3)
        options={}
        for d in range(a,b+1):
            h=len(G)
            p=[y,*range(h,h+d-1),z]
            nx.add_path(G,p)
            options[d]=p
        intervals.append((a,b,options))
        base+=abs(x-y)
    low=base+sum(a for a,b,P in intervals)
    high=base+sum(b for a,b,P in intervals)
    assert high>=2*low
    hit=1<<(low-1).bit_length()
    assert low<=hit<=high
    extra=hit-low
    routed=[]
    for (x,y),(a,b,options) in zip(visits,intervals):
        move=min(extra,b-a)
        extra-=move
        routed+=list(range(x,y,1 if x<y else -1))+options[a+move][:-1]
    assert extra==0
    assert len(routed)==len(set(routed))==hit
    assert all(G.has_edge(a,b) for a,b in zip(routed,routed[1:]+routed[:1]))
    stats["projected cycles"]+=1
    stats["loop tests"]+=count==1
    stats["digon tests"]+=count==2


if __name__=="__main__":
    for H in nx.graph_atlas_g():
        if 4<=len(H)<=7 and H.size()<=10 and nx.is_connected(H):
            for k in [2,3,4]:
                candidates=list(combinations(sorted(H),k))
                rng.shuffle(candidates)
                for combo in candidates[:5]:
                    L=set(combo)
                    if len(H)>k and not H.subgraph(L).size() and nx.is_connected(H.subgraph(set(H)-L)):
                        check_labels(H,L)
    for _ in range(1100):
        check_rail()
    for k in sorted(stats):
        print(k,stats[k])
    print("All checks passed")
