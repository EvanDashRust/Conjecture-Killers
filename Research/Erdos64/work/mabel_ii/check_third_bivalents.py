"""Literal networks, low charges, and the one-third examples."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
from math import gcd
import networkx as nx

cnt=Counter()


def family(j):
    tree=nx.Graph()
    tree.add_node(0)
    layer=[0]
    rungs=[0]
    for i in range(2*j):
        new=[]
        for u in layer:
            for _ in range(1+i%2):
                y=len(tree)
                tree.add_edge(u,y)
                new.append(y)
        layer=new
        if i%2:
            rungs+=layer
    n=len(tree)
    g=nx.disjoint_union(tree,tree)
    g.add_edges_from((v,n+v) for v in rungs)
    return tree,g,rungs


def sharp():
    for j in range(1,9):
        t,g,r=family(j)
        n=len(t)
        assert nx.is_biconnected(g)
        assert set(dict(g.degree).values())=={2,3}
        b=sum(g.degree(v)==2 for v in g if v not in [0,n])
        assert len(g)==6*2**j-4 and 3*b==len(g)+4
        assert len(r)==2**(j+1)-1
        if j<=4:
            opts=[len(p)-1 for p in nx.all_simple_paths(g,0,n)]
            assert len(opts)==len(r) and set(opts)==set(range(1,4*j+2,4))
            cnt["literal equality passages"]+=len(opts)
        if j<=6:
            actual=Counter(len(c) for c in nx.simple_cycles(g))
            needed=Counter(2*nx.shortest_path_length(t,u,v)+2 for u,v in combinations(r,2))
            assert actual==needed and all(k%4==2 and k>=6 for k in actual)
            cnt["literal equality cycles"]+=sum(actual.values())
        cnt["equality orders"]+=1


def is_square(g):
    return any(len(set(g[u])&set(g[v]))>=2 for u,v in combinations(g,2))


def check(g,x,y):
    vals=set(len(p)-1 for p in nx.all_simple_paths(g,x,y))
    diff=gcd(*(v-min(vals) for v in vals))
    if diff in (1,2):
        return
    cnt["congruent"]+=1
    b=sum(g.degree(v)==2 for v in g if v!=x and v!=y)
    D=3*b-len(g)+2
    if D<4:
        assert (D==0 and len(g)==2) or (D==2 and len(g)==3 and vals=={2})
    if D<=5:
        assert ((D==0 and vals=={1}) or (D==2 and vals=={2}) or
                (4<=D<=5 and (3 in vals or {4,7}<=vals or {5,8}<=vals))
                or (D==5 and 2 in vals))
    if nx.is_biconnected(g) and len(g)>=3:
        assert D>=6
        if D<=7:
            assert 1 in vals or {2,5}<=vals or {3,6}<=vals
        cnt["congruent blocks"]+=1


def atlas():
    for g in nx.graph_atlas_g():
        if len(g)<2 or not nx.is_connected(g) or is_square(g):
            continue
        for x,y in combinations(g,2):
            if len(g)>2:
                test=g.copy()
                test.add_edge(x,y)
                if not nx.is_biconnected(test):
                    continue
            cnt["networks in atlas"]+=1
            check(g,x,y)


def symbolic(h):
    # charge and mandatory prices. Cost 6 and 7 use arbitrary residues,
    # chosen above eight to allow every possible cheap-cycle escape.
    block=[(c,(1,)) for c in (4,5)]
    if h==3:
        block.extend((c,ys) for c in (4,5) for ys in [(2,5),(3,6)])
    links=[(0,(1,)),(2,(2,)),(4,(3,))]
    for c,w in block:
        for leads in range(3):
            for extra in range(leads+1):
                cost=c+2-leads+2*extra
                if cost<6:
                    links.append((cost,tuple(i+leads+extra for i in w)))
                    cnt["lead and identification rows"]+=1
    links=list(set(links))+[(z,(p,)) for z in [6,7] for p in range(12*h,13*h)]
    def possible(*amounts):
        return all(sum(z) not in (4,8) for z in product(*amounts))
    for u,v in combinations_with_replacement(links,2):
        a,b=u[1],v[1]
        if (a[0]-b[0])%h or not possible(a,b) or a==b==(1,):
            continue
        cost=u[0]+v[0]-2
        assert cost>=4
        if cost<=5:
            assert 1 in a+b or (h==3 and {2,5}<=set(a+b))
        cnt["parallel pairs"]+=1
    # K4 near-extremal case, actual four arm sums and all internal cycles.
    for z,w in links:
        if 2*w[0]%h:
            continue
        for t in combinations_with_replacement(links,2):
            if t[0][0]+t[1][0]+z>9:
                continue
            for s in combinations_with_replacement(links,2):
                cost=z+sum(r[0] for r in s+t)-4
                if cost>5:
                    continue
                for p,q in (s,s[::-1]):
                    a,b=t[0][1],t[1][1]
                    c,d=p[1],q[1]
                    opts={sum(x) for route in [(a,c),(b,d),(a,w,d),(b,w,c)]
                          for x in product(*route)}
                    if len({x%h for x in opts})>1:
                        continue
                    cnt["congruent low charge K4 rows"]+=1
                    if not (possible(a,b,w) and possible(c,d,w) and possible(a,b,c,d)):
                        continue
                    assert h==3 and cost>=4 and {3,6}<=opts
                    cnt["surviving K4 rows"]+=1


def exceptional():
    # Terminals 0,1 with paths 0-4-2 and 0-5-3, the two near arms at 1
    # bare and the 2,3 rung of length three.
    g=nx.Graph([(0,4),(4,2),(0,5),(5,3),(1,2),(1,3),(2,6),(6,7),(7,3)])
    assert set(len(c) for c in nx.simple_cycles(g))=={5,6,7}
    assert {len(p)-1 for p in nx.all_simple_paths(g,0,1)}=={3,6}
    check(g,0,1)
    # Realize the two-and-five exception with an extra pair of leads.
    h=g.copy()
    nx.add_path(h,[0,8,9,10,1])
    assert {len(p)-1 for p in nx.all_simple_paths(h,8,10)}=={2,5,8}
    assert not {4,8}&{len(c) for c in nx.simple_cycles(h)}
    check(h,8,10)
    h.add_edge(11,8)
    h.add_edge(10,12)
    h.add_edge(11,12)
    assert 8 in {len(c) for c in nx.simple_cycles(h)}
    cnt["exceptional real chains"]+=3


if __name__=="__main__":
    atlas()
    sharp()
    for h in (3,4,5,7):
        symbolic(h)
    exceptional()
    for k,v in sorted(cnt.items()):
        print(k,v)
