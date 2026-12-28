"""Finite tests of chord_corners.md. No graph library or input data.
Labelled rims up to ten, total order at most twelve. Extra mixed fixtures
are supplied directly. No completeness claim outside the displayed family.
"""
from collections import Counter
from itertools import combinations, product

def edge(x,y):return (x,y) if x<y else (y,x)
def edges(C):return {edge(x,y) for x,y in zip(C,C[1:]+C[:1])}
def graph(n,E):
    G=[set() for i in range(n)]
    for x,y in E:
        assert x!=y
        G[x].add(y);G[y].add(x)
    return G
def connected(G,skip):
    todo=[next(i for i in range(len(G)) if i!=skip)]
    seen={skip,*todo}
    for i in todo:
        for j in G[i]-seen:
            todo.append(j);seen.add(j)
    return len(seen)==len(G)
def cycles(G):
    def rec(path,seen):
        x=path[-1]
        for y in G[x]:
            if y==path[0]:
                if len(path)>=3 and path[1]<x:yield tuple(path)
            elif y>path[0] and y not in seen:
                yield from rec(path+[y],seen|{y})
    for x in range(len(G)):
        yield from rec([x],{x})
def extend(n,parts):
    E=edges(tuple(range(n)))
    next_id=n
    for typ,tips in parts:
        v=next_id
        if typ=='chord':E.add(edge(*tips))
        elif typ=='single':
            for i in tips:E.add((i,v))
            next_id+=1
        elif typ=='tree':
            for j,i in enumerate(tips):E.add((i,v+j//2))
            E.add((v,v+1));next_id+=2
        elif typ=='triangle':
            for j,i in enumerate(tips):E.add((i,v+j))
            E.update(edges((v,v+1,v+2)));next_id+=3
        elif typ=='diamond':
            E.update([(tips[0],v),(tips[1],v+1)])
            E.update(set(combinations(range(v,v+4),2))-{(v,v+1)})
            next_id+=4
        else:raise ValueError(typ)
    return graph(next_id,E)

def cases():
    for n in range(4,11):
        def rec(remaining,blocks,cost):
            if not remaining:
                yield n,blocks
                return
            i=min(remaining)
            for typ,num,extra in [('chord',2,0),('single',3,1),('tree',4,2),('triangle',3,3),('diamond',2,4)]:
                if cost+extra>12:continue
                for tup in combinations(sorted(remaining-{i}),num-1):
                    group=(i,)+tup
                    if any((j+1)%n in group for j in group):continue
                    for t in range(3 if typ=='tree' else 1):
                        q=[i,tup[t],*(j for j in tup if j!=tup[t])]
                        yield from rec(remaining-set(q),blocks+[(typ,tuple(q))],cost+extra)
        yield from rec(set(range(n)),[],n)

def paths(G,n,x,y):
    # One real path per attainable length inside the unique component.
    result={}
    def visit(Q):
        z=Q[-1]
        if len(Q)>1 and y in G[z]:result[len(Q)]=Q+[y]
        for u in G[z]:
            if u>=n and u not in Q:visit(Q+[u])
    visit([x])
    assert result
    return result

def audit(n,parts,S,check_longest=True):
    C=tuple(range(n));rim=set(C);Gr=extend(n,parts)
    assert all(len(v)==3 for v in Gr)
    if check_longest and any(len(z)>n for z in cycles(Gr)):return
    assert all(connected(Gr,i) for i in range(len(Gr)))
    ch={edge(*p) for typ,p in parts if typ=='chord'}
    T={j for x in ch for j in x}
    small=[p for typ,p in parts if typ!='chord' and len(p)==2]
    big=[p for typ,p in parts if len(p)>=3]
    menus={edge(i,j):paths(Gr,n,i,j) for typ,p in parts if typ!='chord' for i,j in combinations(p,2)}
    L=graph(n,edges(C)|ch)
    old=sum(len(z)==n for z in cycles(L))
    S['longest rims']+=1
    if not big and not small:S['spanning']+=1
    assert len(ch)>=2
    tau=lambda x:int((x+1)%n in T)+int((x-1)%n in T)
    if any(len(p)>1 for p in menus.values()):S['variable price rims']+=1
    if old%2 and (big or small):
        S['odd H with exterior']+=1
        assert 6<=sum(max(0,3-sum(tau(x)==0 for x in H)) for H in big)<=4*len(ch)
        lower=min(max(p) for p in menus.values())-2
        if lower>=1:
            assert 6*lower+3<=sum(sum(sorted(tau(x) for x in H)[:3]) for H in big)<=4*len(ch)
    for anchors in product(*big):
        if any((x+1)%n in anchors for x in anchors):continue
        S['anchor tuples']+=1
        if old%2 and (big or small):assert sum(tau(x)>0 for x in anchors)>=2
        for k in range(1,len(big)+1):
            for A in combinations(range(len(big)),k):
                adj={(anchors[i]+d)%n for i in A for d in (-1,1)}
                assert min(len(adj.intersection(big[i])) for i in A)<=1
                S['nonempty subfamilies']+=1
        extra={edge(*p) for p in small}
        for a,H in zip(anchors,big):
            extra.update(edge(a,b) for b in H if b!=a)
        J=graph(n,edges(C)|ch|extra)
        odd={i for i,v in enumerate(J) if len(v)%2}
        assert odd
        counts=Counter()
        countOld=0
        for z in cycles(J):
            if not odd<=set(z):continue
            S['odd covering cycles']+=1
            used=edges(z)
            counts.update(used)
            bypass={x for i,x in enumerate(z) if x in anchors and
                    edge(x,z[i-1]) in extra and edge(x,z[(i+1)%len(z)]) in extra}
            skeleton=tuple(x for x in z if x not in bypass)
            away=rim-set(z)
            assert all(len(p)%2==1 for x,p in zip(anchors,big) if x in away)
            R=rim-set(skeleton)
            assert R<=set(anchors)
            neigh={(x+d)%n for x in R for d in (-1,1)}
            assert len(neigh)==2*len(R)
            direct=used&ch
            s=sum(len(neigh.intersection(q)) for q in direct)
            alt=edges(skeleton)-edges(C)-direct
            # A bypass can leave only two rim sites. In the displayed cubic
            # fixtures all surviving alternatives contain at least four.
            assert len(skeleton)>=3
            if not s:
                assert not R and not alt and len(z)==n
                countOld+=1
            else:S['positive payment']+=1
            assert s<=sum(tau(x) for x in R)
            ps=[(x,y) for x,y in zip(skeleton,skeleton[1:]+skeleton[:1])]
            options=[]
            for x,y in ps:
                q=edge(x,y)
                if q not in alt:options.append([[x,y]]);continue
                options.append([p if p[0]==x else p[::-1] for p in menus[q].values()])
            for choice in product(*options):
                walk=[x for p in choice for x in p[:-1]]
                assert len(walk)==len(set(walk))<=n
                assert all(y in Gr[x] for x,y in zip(walk,walk[1:]+walk[:1]))
                actual=sum(2*(len(p)-3)+2-len(neigh.intersection((p[0],p[-1]))) for p in choice if len(p)>2)
                assert s-actual==2*(n-len(walk))
                assert sum(len(p)-3 for p in choice if len(p)>2)+len(alt)-len(bypass)<=len(away)
                S['physical lifts']+=1
        assert countOld==old
        assert all(c%2==0 for c in counts.values())

def main():
    S=Counter()
    for n,p in cases():
        S['candidates']+=1
        audit(n,p,S)
    pet=[('chord',(0,5)),('single',(1,4,7)),('chord',(2,6)),('chord',(3,8))]
    def shift(base):
        return [(t,tuple(x+base for x in q)) for t,q in pet]
    def diamonds(k):
        return [('chord',(5*i+a,5*i+a+2)) for i in range(k) for a in (1,2)]
    banks=[
        (18,shift(0)+shift(9)),
        (20,shift(1)+shift(11)+[('diamond',(0,10))]),
        (10,diamonds(2)+[('diamond',(0,5))]),
        (15,diamonds(3)+[('triangle',(0,5,10))]),
        (20,diamonds(4)+[('tree',(0,10,5,15))])
    ]
    for n,p in banks:
        before=S['longest rims']
        S['candidates']+=1
        audit(n,p,S)
        assert S['longest rims']==before+1
    assert S['positive payment'] and S['variable price rims'] and S['odd H with exterior']
    for k in sorted(S):print(k,S[k])
if __name__=='__main__':
    assert __debug__
    main()
