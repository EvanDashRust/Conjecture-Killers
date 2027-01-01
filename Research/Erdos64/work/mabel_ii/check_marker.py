"""Actual cycle and edge-deletion tests for the one-marker theorem.
The two ten-vertex starting graphs are specified without any contraction.
"""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx
from check_graphs import (three_connected, mask_edges, circuits, mask,
                          matching_masks, bitlist, connected_after)
from stress_cubic import graphs


def ladder(m,swap):
    g = nx.Graph()
    f = [(1,5),(2,8),(3,9),(4,7)]
    nx.add_cycle(g,[0,8,9])
    nx.add_cycle(g,[5,6,7])
    g.add_edges_from([(2,3),(1,4)])
    p,q = 0,3
    for j in range(m-4):
        x,y = 10+2*j,11+2*j
        f.append((x,y))
        g.add_edges_from([(p,x),(q,y)])
        p,q=x,y
    g.add_edges_from([(p,6),(q,1)] if swap else [(p,1),(q,6)])
    g.add_edges_from(f)
    g.add_edge(2,4)
    return g,f,(2,4)


def sharp():
    lifted=base=0
    for m in range(4,16):
        for swap in (0,1):
            g,f,e=ladder(m,swap)
            assert three_connected(g) and nx.is_matching(g,f)
            assert len(g)==2*m+2 and set(dict(g.degree).values())=={3}
            if m==4:
                for rem in combinations(g,2):
                    assert connected_after(g,rem)
                    base+=1
            es=mask_edges(g)
            labels=mask(es,f)
            marker=mask(es,[e])
            cycles=circuits(g,es)
            opened = [c for c in cycles if not c & marker]
            via = [c & labels for c in cycles if c&marker]
            assert max((c & labels).bit_count() for c in opened)==2
            if swap==m%2:
                assert max(c.bit_count() for c in via)==m-1
                assert {labels^(1<<i) for i in bitlist(labels)}<=set(via)
                assert all(c.bit_count()%2!=m%2 for c in via)
            else:
                assert labels in via
            lifted+=len(cycles)
    print("Ten-site two-deletions checked",base)
    print("Sharp and opposite orientations through m=15, simple cycles",lifted)


def check_host(g,rng,stats,limit=180):
    assert three_connected(g)
    es=mask_edges(g)
    cycles=circuits(g,es)
    allbits=(1<<len(es))-1
    for k in range(4,len(g)//2+1):
        fs=list(matching_masks(es,k))
        if len(fs)>limit:
            fs=rng.sample(fs,limit)
        for f in fs:
            stats['matchings']+=1
            hits=[c for c in cycles if (c&f).bit_count()>=3]
            assert hits
            common=allbits^f
            for c in hits:
                common &= c
            # A non-designated marker can make the opened optimum zero
            # precisely when it is in the intersection of all good circuits.
            stats['tests']+=len(es)-k
            if not common:
                continue
            assert all(any(c&(f^(1<<i))==(f^(1<<i)) for c in hits)
                       for i in bitlist(f)), (es,list(bitlist(f)),k,hits)
            stats['zero']+=common.bit_count()
            stats['full' if any(c&f==f for c in hits) else 'miss_one']+=common.bit_count()
            stats['largest']=max(k,stats['largest'])


def random_tests():
    rng=Random(20270102)
    stats=Counter()
    for n in [8,10,12,14]:
        for i in range(40):
            for extra in (False,True):
                g=graphs(i,n)
                if extra:
                    g.add_edges_from(rng.sample(list(nx.non_edges(g)),2))
                check_host(g,rng,stats,70)
                stats['graphs']+=1
    for m in range(4,9):
        for swap in (0,1):
            g,f,e=ladder(m,swap)
            check_host(g,rng,stats,100)
            stats['graphs']+=1
    for m in range(4,8):
        for swap in (0,1):
            g,f,e=ladder(m,swap)
            # Make the common-end stars far from cubic as a negative control.
            rng.shuffle(f)
            g.add_edges_from((f[0][0],u) for u in range(2*m+2)
                             if u!=f[0][0] and not g.has_edge(f[0][0],u))
            check_host(g,rng,stats,40)
            stats["graphs"]+=1
    print("Additional cubic and higher-degree checks",dict(sorted(stats.items())))


if __name__=="__main__":
    assert __debug__
    sharp()
    random_tests()
