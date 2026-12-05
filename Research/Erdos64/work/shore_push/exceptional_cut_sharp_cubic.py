"""Explicit cyclically-four-edge-connected cubic sharpness control at width six."""

from collections import Counter
from itertools import combinations

from width_six_marked_vertex_control import BODY, cover, all_cycles, connected, donor


def main():
    # Left vertex 0 attached to one socket of a theta. The right side is the
    # earlier 16-site six-socket body with all labels offset by eight.
    left=((1,3),(3,2),(1,4),(4,5),(5,2),(1,6),(6,7),(7,2),(0,4))
    right=tuple((8+u,8+v) for u,v in BODY)
    joins=((0,12),(0,17),(3,10),(5,20),(6,14),(7,22))
    mark=(3,10)
    es=left+right+joins
    adj=cover(es,24)
    assert set(map(len,adj))=={3}
    all_sites=set(range(24))
    for cut in combinations(es,3):
        for u,v in cut:
            adj[u].remove(v);adj[v].remove(u)
        active={v for v in all_sites if adj[v]}
        assert len(active)>=23 and connected(adj,active)
        for u,v in cut:
            adj[u].add(v);adj[v].add(u)
    full=all_cycles(adj)
    off=all_cycles(cover(tuple(e for e in es if e!=mark),24))
    assert not full[3] and not full[4] and full[8]==4
    assert not off[4] and not off[8] and off[16]>0
    # Match this actual graph's two nested decompositions. The extra left
    # vertex 0 together with the seven-site theta gives cut size six.
    tree=((0,donor(1,False)),(donor(8,False),donor(15,True)))
    cuts=[]
    def sites(t):
        if isinstance(t,int):
            result={t}
        else:
            a,b=map(sites,t);assert not (a&b);result=a|b
        if len(result)<24:
            cuts.append((result,sum((u in result)!=(v in result) for u,v in es)))
        return result
    assert sites(tree)==all_sites
    assert all(d<=5 or (d==6 and s in [set(range(8)),set(range(8,24))]) for s,d in cuts)
    print('24 sites, 36 edges, simple cubic triangle-free, no nontrivial cut through three edges')
    print('exceptional carving cut 6, other cuts at most 5; designated edge',mark)
    print('full dyadic cycle counts',dict((k,full[k]) for k in (4,8,16)))
    print('dyadic cycle counts after deletion',dict((k,off[k]) for k in (4,8,16)))


if __name__=='__main__':
    main()
