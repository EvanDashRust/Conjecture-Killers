"""Independent exact price checks of the Level 4 scale family."""
from itertools import combinations, product
from collections import Counter
import json
import networkx as nx

from scales import Wires, family, all_cycles, info, menus, addsets,dyadic


def arm_menu(p,t):
    return set(range(p-3,p+1)) | set(range(t+p-14,t+p-7))


def check_levels(d,levels):
    assert 8+80*len(levels)<=d
    s=d+9*(d//32)+4+15*len(levels)
    for p,t in levels:
        assert p>=128 and dyadic(p) and dyadic(t) and t>=4*p
        assert s<2*p
        assert 2*p+s<t
        assert 2*p-6-70>5*(d//32)+4
        sets=arm_menu(p,t)
        both=addsets(sets,sets)
        # Possible external costs on a crossing using the largest active scale.
        # Check whole intervals at once, not just their endpoints.
        for x in both:
            nextpow=1<<(x+6).bit_length()
            assert x+s<nextpow
        s+=2*(p+t)


def menus_and_descent(p,t,c):
    old=family(128,[(p,t)],"owner")
    ans=menus(old,range(6))
    base=arm_menu(p,t)
    expected=addsets(base,base)
    for (a,b),vals in ans.items():
        assert 2*p in vals
        near={z for z in vals if z<2*p-6}
        assert near==({15} if (a,b)==(0,1) else set())
        assert set(vals) >= expected
        assert all(z in expected or z==15 or z-7 in expected or z-8 in expected
                   for z in vals)
        c["old_pairs"]+=1
    new=family(128,[(p,t)],"high")
    nxt=menus(new,range(7))
    assert all(z==expected for z in nxt.values())
    assert min(expected)==2*p-6 and max(expected)==2*t+2*p-16
    assert not any(dyadic(x) for x in all_cycles(new))
    c["high_pairs"]+=len(nxt)
    arm=Wires()
    arm.arm(arm.site(),arm.site(),p,t)
    assert menus(arm,[0,1])[0,1]==base
    # Extract the actual residual networks after deleting the shortest
    # through price. Independent check by operating on literal open sites.
    g=nx.Graph()
    g.add_edges_from((a,b) for a,b,w in new.literal())
    labels=set(range(7))
    x,y=0,1
    shortest=nx.shortest_path(g,x,y)
    assert len(shortest)-1==2*p-6 and not labels.intersection(shortest[1:-1])
    on=set(shortest)|labels
    parts=[]
    for group in nx.connected_components(g.subgraph(set(g)-on)):
        pair=tuple(sorted(nx.node_boundary(g,group)))
        assert len(pair)==2
        visit=g.subgraph(group | set(pair)).copy()
        if visit.has_edge(*pair):
            visit.remove_edge(*pair)
        if len(visit)==3:
            vals={2}
        else:
            w=Wires()
            w.links=[(a,b,1) for a,b in visit.edges()]
            vals=menus(w,pair)[pair]
        assert vals in ({2},base,set(range(t-3,t+1)))
        parts.append((pair,vals))
    assert Counter(min(vals) for pair,vals in parts)=={2:6,p-3:5,t-3:2}
    for j in range(1<<len(parts)):
        pick=[a for i,a in enumerate(parts) if j>>i&1]
        used=set().union(*(set(pair) for pair,vals in pick))
        if len(used)<6:
            continue
        assert all(min(vals)==2 or any(dyadic(z) for z in vals) for _,vals in pick)
        assert any(any(dyadic(x+y) for x in a for y in b)
                   for (_,a),(_,b) in combinations(pick,2))
        c["blocked_selections"]+=1


def verify_compression():
    c=Counter()
    for g in nx.graph_atlas_g():
        if not 2<=len(g)<=6 or not nx.is_connected(g):
            continue
        w=Wires()
        w.n=len(g)
        for j,(x,y) in enumerate(g.edges()):
            w.path(x,y,1+j%3)
        literal=nx.Graph()
        literal.add_edges_from((x,y) for x,y,_ in w.literal())
        assert all_cycles(w)==set(map(len,nx.simple_cycles(literal)))
        c["atlas"]+=1
    for i,(d,levels) in enumerate(((128,[(128,1024)]),
                     (256,[(256,1024),(2048,8192),(16384,65536)]))):
        check_levels(d,levels)
        f=family(d,levels)
        exact=info(f,literal=i==0)
        assert not exact["dyadics"] and exact["bivalents"]>=2
        if not i:
            assert all_cycles(f,split=False)==all_cycles(f)
        print("host",json.dumps(exact,sort_keys=True))
        if i:
            quotient=family(d,levels,"fold")
            result=info(quotient)
            assert not result["dyadics"] and result["bivalents"]>=2
            assert result["n"]<exact["n"]
            print("six colors",json.dumps(result,sort_keys=True))
    for p,t in ((128,1024),(256,1024)):
        menus_and_descent(p,t,c)
    # Geometric-price stress checks using integers only.
    for j in range(7,23):
        d=1<<j
        m=min(400,(d-8)//80)
        p=8*d
        levels=[]
        for _ in range(m):
            t=p*d
            levels.append((p,t))
            p=16*t
        check_levels(d,levels)
        c["scalar_stress"]+=m
    print("checks",json.dumps(c,sort_keys=True))


if __name__=="__main__":
    verify_compression()
