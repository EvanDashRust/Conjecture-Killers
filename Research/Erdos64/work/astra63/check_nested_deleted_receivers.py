"""Nested path transfer tests on synthetic 2-connected hosts. Requires networkx.

Small graphs need not avoid powers. No application of the terminal comparison.
"""
from itertools import combinations, product
from collections import Counter
import networkx as nx


stats=Counter()


def paths(h,s,t):
    return list(nx.all_simple_paths(h,s,t))


def edges(p):
    return {frozenset(pair) for pair in zip(p,p[1:])}


def check(child_on_y,flag1,flag2,reverse):
    # An opened K4 with ports a,b and nonports y,t. Also add two
    # opened K4s in different slots, plus two real exterior returns.
    g=nx.Graph()
    g.add_edges_from([('a','y'),('a','t'),('b','y'),('b','t'),('y','t')])
    g.add_edges_from([('a','o'),('o','b'),('a','p'),('p','q'),('q','b')])
    records={}
    slots={}
    def install(tag,left,right,fl,fr):
        g.remove_edge(left,right)
        a,b=(tag+'a' if fl else left,tag+'b' if fr else right)
        if fl:
            g.add_edge(left,a)
        if fr:
            g.add_edge(right,b)
        m,n,z,w=tag+'m',tag+'n',tag+'z',tag+'w'
        inside=edges([a,m,b,n,a]) | edges([m,n]) | edges([m,z,w,b])
        g.add_edges_from([tuple(sorted(e)) for e in inside])
        records[tag]=(a,b,m,n,z,w,inside)
        # The m-b slot offers a direct edge or a detour.
        slots[tag]=(m,b,{z,w})
    u,v=('y','t') if child_on_y else ('b','t')
    if reverse:
        u,v=v,u
    install('Q',u,v,flag1,flag2)
    install('R','a','y',flag2,flag1)
    # Mark a surviving independent parent slot on y-b.
    g.add_edges_from([('y','r'),('r','s'),('s','b')])
    slots['P']=('y','b',{'r','s'})
    assert nx.is_biconnected(g)
    for tag,(a,b,m,n,z,w,internal) in records.items():
        exterior=g.copy()
        exterior.remove_edges_from([tuple(e) for e in internal])
        exterior.remove_nodes_from([m,n,z,w])
        ext_paths=paths(exterior,a,b)
        ext_menu={len(p)-1 for p in ext_paths}
        assert set().union(*(edges(p) for p in ext_paths))=={frozenset(e) for e in exterior.edges()}
        for root in (m,n):
            h=g.copy()
            h.remove_node(root)
            if root==m:
                h.remove_nodes_from([z,w])
            assert nx.is_biconnected(h)
            for x,y in combinations(sorted(set((a,b,m,n,z,w)) & set(h)),2):
                pths=paths(h,x,y)
                actual={tuple(p) for p in pths}
                qset={len(p)-1 for p in pths}
                has_ext=False
                for p in pths:
                    if a not in p or b not in p:
                        continue
                    l,r=sorted((p.index(a),p.index(b)))
                    if not edges(p[l:r+1]) <= {frozenset(e) for e in exterior.edges()}:
                        continue
                    for e in ext_paths:
                        alt=e if p[l]==a else e[::-1]
                        p1=p[:l]+alt+p[r+1:]
                        assert tuple(p1) in actual and len(set(p1))==len(p1)
                        stats["exact outside replacements"]+=1
                    assert {c+len(p)-1-(r-l) for c in ext_menu}<=qset
                    has_ext=True
                    break
                assert has_ext
                for other,(i,j,op) in slots.items():
                    if other==tag:
                        continue
                    assert i in h and j in h
                    assert any(j in p and i in p and abs(p.index(i)-p.index(j))==1 for p in pths)
                    assert any(c+2 in qset for c in qset)
                    stats["sibling or ancestor menu translations"]+=1
    # Delete the actual parent receiver y. Only test the reverse
    # transfer through the child not in a deleted slot.
    old={'a','b','t','o','p','q'}
    if not child_on_y:
        old.update(records['Q'][:6])
    h=g.subgraph(old).copy()
    assert nx.is_biconnected(h)
    if not child_on_y:
        i,j,op=slots['Q']
        for x,y in combinations(sorted(old-{'o','p','q'}-op),2):
            pths=paths(h,x,y)
            qset={len(p)-1 for p in pths}
            assert any(j in p and i in p and abs(p.index(i)-p.index(j))==1 for p in pths)
            assert any(c+2 in qset for c in qset)
            stats["surviving child replacements"]+=1
        h.remove_nodes_from(['o','p','q'])
        assert any(i in p and j in p and abs(p.index(i)-p.index(j))==1
                   for p in paths(h,'a','b'))
        stats['root without exterior']+=1
    else:
        assert not (slots['Q'][2] & old)
        stats['single disappearing slot']+=1
    stats["hosts"]+=1


for args in product((False,True), repeat=4):
    check(*args)
for name,value in sorted(stats.items()):
    print(name,value)
