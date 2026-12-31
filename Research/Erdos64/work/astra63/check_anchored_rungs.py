"""Bounded checks of the short-link cuts and the actual splice.
Does not optimize length or certify a global expander."""
from itertools import combinations
from collections import Counter
from random import Random


def dist(m,a,b):
    return min((a-b)%m, (b-a)%m)


def arc(m,a,b,x):
    return (x-a)%m <= (b-a)%m


def crosses(m,e,f):
    return arc(m,*e,f[0]) != arc(m,*e,f[1])


def short_arc(m,e):
    a,b=e
    return e if (b-a)%m <= (a-b)%m else e[::-1]


def check_cut(m,K,links,rng,stats):
    # K is the allowable distance of a close pair in a crossing.
    far=[e for e in links if dist(m,*e)*8>=m]
    guards=[]
    if far:
        c,d=far[0]
        guards=[c,d]
        stats["balanced"]+=1
    else:
        goals=[]
        for x in (0,m//2):
            hits=[e for e in links if arc(m,*short_arc(m,e),x)]
            if hits:
                e=max(hits,key=lambda e:dist(m,*e))
                goals.append(rng.choice(e))
                guards.extend(e)
            else:
                goals.append(x)
                guards.append(x)
        c,d=goals
        stats["two cuts"]+=1
    assert dist(m,c,d)*8>=m-8
    for e in links+[(i,(i+1)%m) for i in range(m)]:
        if any(dist(m,v,u)<=K for v in e for u in guards):
            continue
        assert not crosses(m,(c,d),e)
        stats["surviving cut tests"]+=1


def curvetests(rng,stats):
    for z in range(180):
        m=128+rng.randrange(180)
        K=rng.randrange(1,6)
        links=[]
        for _ in range(120):
            a=rng.randrange(m)
            b=rng.randrange(m) if z%2 else (a+rng.randrange(1,m//8))%m
            if a==b:continue
            e=(a,b)
            for f in links:
                if crosses(m,e,f) and min(dist(m,i,j)for i,j in combinations(e+f,2))>K:
                    break
            else:
                links.append(e)
        check_cut(m,K,links,rng,stats)


def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))


def chain(P):
    return {edge(a,b) for a,b in zip(P,P[1:])}


def checkcycle(E):
    g={}
    for a,b in E:
        g.setdefault(a,[]).append(b)
        g.setdefault(b,[]).append(a)
    assert all(len(n)==2 for n in g.values())
    v=min(g);w=g[v][0]
    path=[v]
    while w!=path[0]:
        assert w not in path
        path.append(w)
        u=next(x for x in g[w] if x!=v)
        v,w=w,u
    assert len(path)==len(g)
    return path


def splice(k,rng,stats):
    # k P intervals. Four separate anchor intervals in each. Each anchor
    # has a true rail edge in C and one unused adjacency reaching D.
    T=2*rng.randrange(1,8)
    P=[];Q=[];F=set();EC=set();ED=set();W=[];G=[];A=[]
    name=0
    for i in range(k):
        p=[];C=[];w=[]
        for _ in range(4):
            a,b=name,name+1
            body=list(range(name+2,name+2+T))
            c=name+2+T
            name=c+1
            p.extend([a,b]+body+[c])
            C.extend([(0,a),(0,b),(1,b),(1,c),(0,c)])
            w.append(((0,a),(0,b),(0,body[0])))
            G.extend(body)
            A.append(a)
            Q.extend([b,c])
            ED.update(edge((0,u),(0,v))for u,v in zip(body[::2],body[1::2]))
        EC.update(chain(C));P.append(p);W.append(w)
    for i in range(k):
        F.add(edge((0,P[i][-1]),(0,P[(i+1)%k][0])))
    EC.update(F)
    Q.extend(A)
    pairs=list(zip(G[1::2],G[2::2]+G[:1]))
    rng.shuffle(pairs)
    for u,v in pairs:Q.extend([u,v])
    ED.update(edge((1,u),(1,v))for u,v in pairs)
    ED.update(edge((0,u),(1,u))for u in G)
    X=F|chain([(1,i) for i in Q])|{edge((0,i),(1,i))for i in range(name)}
    for p in P:X.update(chain([(0,i)for i in p]))
    assert EC<=X and ED<=X
    C=checkcycle(EC);D=checkcycle(ED)
    assert not set(C)&set(D)
    for w in W:
        for (a,b,u),(c,d,v) in combinations(w,2):
            assert edge(a,b) in EC and edge(c,d) in EC
            assert edge(b,u) in X and edge(d,v) in X
            i,j=sorted([C.index(b),C.index(d)])
            e1=chain(C[i:j+1])
            e2=EC-e1
            if e1 & F:e1,e2=e2,e1
            assert not e1&F and F<=e2
            i,j=sorted([D.index(u),D.index(v)])
            d1=chain(D[i:j+1])
            d2=ED-d1
            score=lambda E:sum(x[0]!=y[0] for x,y in E)
            dkeep=max((d1,d2),key=score)
            E=e2|dkeep|{edge(b,u),edge(d,v)}
            assert len(checkcycle(E))>=3 and F<=E<=X
            assert 2*score(E)>=len(G)
            stats["actual giant splices"]+=1


def main():
    rng=Random(3135132);stats=Counter()
    curvetests(rng,stats)
    for k in range(1,10):
        for _ in range(4):splice(k,rng,stats)
    for e,v in sorted(stats.items()):print(e,v)
    print("No global expansion hypothesis or asymptotic threshold checked")


if __name__=="__main__":main()
