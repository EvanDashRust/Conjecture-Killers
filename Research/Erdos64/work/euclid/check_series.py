"""Adversarial checks for simultaneous exact-price tree splits."""
from collections import Counter
from itertools import combinations,product
import json
import networkx as nx
from series_repair import classes, deficit, maximal_assignment,surgery
from repair import maximum
from check_repair import series


def canonical(c):
    start=c.index(min(c))
    a=c[start:]+c[:start]
    return min(tuple(a),tuple([a[0]]+a[:0:-1]))


def verify_lifting(g,expanded,back,paid):
    found=Counter()
    for c in nx.simple_cycles(expanded):
        p=[back[u] for v,u in zip(c[-1:]+c[:-1],c) if back[v]!=back[u]]
        assert len(p)==len(set(p))>=3 and nx.is_simple_path(g,p)
        assert g.has_edge(p[-1],p[0])
        assert len(c)-len(p)==sum(v in paid for v in p)
        found[canonical(p)]+=1
    assert found==Counter(canonical(x) for x in nx.simple_cycles(g))


def direct_split(J,choices):
    g=nx.Graph()
    new={x:max(J)+i+1 for i,x in enumerate(choices)}
    def out(x,y):
        return new[x] if x in choices and y in choices[x] else x
    g.add_edges_from((out(x,y),out(y,x)) for x,y in J.edges())
    g.add_edges_from(new.items())
    return g,{v:v if v in J else next(x for x,y in new.items() if y==v) for v in g}


def test(g,counts,enumerate_pairs=True):
    answer=classes(g)
    cs=list(nx.simple_cycles(g))
    low=[x for x,d in g.degree if d==2]
    high=[x for x,d in g.degree if d>=4]
    flags={x:tuple(int(x in c) for c in cs) for x in low}
    for a,b in answer:
        assert set(a)=={x for x in low if flags[x]==flags[a[0]]}
    assignment=maximal_assignment(g)
    d=deficit(g)
    assert d==len(low)-len(assignment)
    h,exp,back=surgery(g,assignment)
    verify_lifting(g,exp,back,set(assignment))
    assert Counter(map(len,nx.simple_cycles(h)))==Counter(map(len,cs))
    counts["graphs"]+=1
    counts["multi_gate"]+=len(set(assignment.values()))<len(assignment)
    counts["new_repairs"]+=len(maximum(g)[1])<len(low)-1 and d<=1
    if not enumerate_pairs or not low or not high:
        return
    options={}
    for v in high:
        row={}
        ns=sorted(g[v])
        for k in range(1,len(ns)-2):
            for l in combinations(ns[1:],k):
                s=frozenset([ns[0],*l])
                def cross(c):
                    if v not in c:
                        return 0
                    j=c.index(v)
                    return int((c[j-1] in s)!=(c[(j+1)%len(c)] in s))
                row[s]=tuple(cross(c) for c in cs)
        options[v]=row
        for x in low:
            assert (v in next(b for a,b in answer if x in a))==any(r==flags[x] for r in row.values())
    available={}
    for k in range(len(low)+1):
        for S in combinations(low,k):
            key=tuple(sum(int(v in c) for v in S) for c in cs)
            available.setdefault(key,[]).append(set(S))
    for number in range(1,min(3,len(high))+1):
        for targets in combinations(high,number):
            for splits in product(*(options[v] for v in targets)):
                gain=tuple(map(sum,zip(*(options[v][side] for v,side in zip(targets,splits)))))
                counts["binary_systems"]+=1
                for pay in available.get(gain,[]):
                    assert len(pay)==number and len(pay)<=len(assignment)
                    assert all(options[v][side] in flags.values() for v,side in zip(targets,splits))
                    exp,back=direct_split(g,dict(zip(targets,splits)))
                    verify_lifting(g,exp,back,pay)
                    counts["identities"]+=1


def shared_center(z):
    # A universal vertex with distinct binary cut partitions on the rim.
    # The two end triangles avoid unpaid low leaves. This is not dyadic-free.
    a=nx.Graph()
    g=0
    nx.add_cycle(a,[1,2,3])
    nx.add_cycle(a,[4,5,6])
    a.add_edges_from((0,v) for v in range(1,7))
    prev=3
    j=7
    for i in range(z):
        a.add_edge(prev,j)
        if i<z-1:
            a.add_edges_from([(j,j+1),(j+1,g)])
            prev=j+1
            j+=2
        else:
            a.add_edge(j,4)
    return a


def crossing_control():
    # The two split partitions at the sides of K(2,4) are transverse.
    # A dirty expanded cycle is possible even though either split alone
    # cannot be dirty. No compensating set of low sites realizes this shift.
    g=nx.complete_bipartite_graph(2,4)
    h,back=direct_split(g,{0:{2,3},1:{2,4}})
    assert any(len(c)==8 and len({back[v] for v in c})<8 for c in nx.simple_cycles(h))
    for x,s in ((0,{2,3}),(1,{2,4})):
        t,b=direct_split(g,{x:s})
        for c in nx.simple_cycles(t):
            p=[b[j] for i,j in zip(c[-1:]+c[:-1],c) if b[i]!=b[j]]
            assert len(p)==len(set(p))
    costs=[int((i in {2,3})!=(j in {2,3}))+int((i in {2,4})!=(j in {2,4}))
           for i,j in combinations(range(2,6),2)]
    assert len({costs[0]+costs[5],costs[1]+costs[4],costs[2]+costs[3]})>1
    print("two clean splits can be jointly dirty",costs)


if __name__=="__main__":
    c=Counter()
    for g in nx.graph_atlas_g():
        if len(g)>=3 and nx.is_biconnected(g):
            test(g,c)
    print("atlas incidence audit",json.dumps(c,sort_keys=True))
    c=Counter()
    for k in range(2,5):
        for n in range(1,5):
            test(series(k,n),c)
    for z in range(2,10):
        g=shared_center(z)
        test(g,c,z<=4)
        assert deficit(g)==0
    for n in range(4,8):
        test(nx.complete_bipartite_graph(2,n),c)
    crossing_control()
    print("synthetic audit",json.dumps(c,sort_keys=True))
    assert c["new_repairs"] and c["multi_gate"] and c["identities"]
