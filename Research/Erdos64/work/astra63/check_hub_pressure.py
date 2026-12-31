"""Finite placement controls for proper_terminal_count and short_hub_pressure.
No asymptotic graph, expansion, or comparison theorem is checked here.
Requires NetworkX.
"""
from itertools import combinations
from random import Random
import networkx as nx


def proper(g, core, x, y):
    return list(nx.all_simple_paths(g.subgraph(core|{x,y}),x,y))


def check_entrance(rng):
    systems, rows, largest = 0, 0, 0
    for w in nx.graph_atlas_g():
        if len(w)<2 or len(w)>5 or not nx.is_connected(w):
            continue
        n=len(w)
        for _ in range(4):
            g=w.copy()
            contacts=list(range(n,n+4))
            for c in contacts:
                for v in rng.sample(range(n),rng.randint(1,min(n,3))):
                    g.add_edge(c,v)
            core=set(w)
            menus={}
            for a,b in combinations(contacts,2):
                paths=proper(g,core,a,b)
                assert paths
                menus[a,b]=paths
                menus[b,a]=[p[::-1] for p in paths]
            p=max(len(path)-1 for paths in menus.values() for path in paths)
            for x in contacts:
                z=max((v for v in contacts if x!=v),
                      key=lambda v:max(len(t) for t in menus[x,v]))
                rail=max(menus[x,z],key=len)
                assert 2*(len(rail)-1)>=p
                for y in set(contacts)-{x,z}:
                    for i,u in enumerate(rail[:-1]):
                        for tail in nx.all_simple_paths(
                                g.subgraph((core-set(rail))|{u,y}),u,y):
                            total=rail[:i]+tail
                            assert total in menus[x,y]
                            rows+=1
            systems+=1
            largest=max(largest,p)
    return systems,rows,largest


def powers():
    count=0
    for d in range(64,4097,7):
        j=1<<(d.bit_length()-1)
        for step in range(1,11):
            for h in (4*step,10*step,24*step):
                if h>d:
                    continue
                for v in range(1,d-h+1,7):
                    # Midpoint 2v+h in doubled units, allowing either parity.
                    q=4
                    while 2*q<2*v+h:
                        q*=2
                    assert 0<=2*q-2*v-h<=2*j
                    a=max(0,q-v-h)
                    b=min(j,q-v)
                    assert b-a>=min(h//2,j)
                    # Test a translated interval of a whole residue block
                    # against the one progression.
                    p=a+((q-v-a)%step)
                    assert a<=p<=b and 0<=q-v-p<=h and (q-v-p)%step==0
                    count+=1
    return count


def approach(rng):
    count=0
    for n in range(20,80):
        g=nx.path_graph(n)
        bins=[list(range(i,min(n,i+5))) for i in range(0,n,5)]
        active=list(range(len(bins)))
        for i,rail in enumerate(bins):
            alt=[rail[0],n+i,rail[-1]]
            g.add_edges_from(zip(alt,alt[1:]))
        # Attach an entry either directly on the spine or through a local bypass.
        for hit in rng.sample(list(g),10):
            a=-1
            g.add_edge(a,hit)
            if hit<n:
                q=hit
                entrance=[a,q]
            else:
                q=bins[hit-n][-1]
                entrance=[a,hit,q]
            chosen=max((list(range(0,q//5)),list(range(q//5+1,len(bins)))),key=len)
            assert len(chosen)>=(len(bins)-1)/2
            goal=n-1 if min(chosen)>q//5 else 0
            step=1 if goal>q else -1
            for trial in range(4):
                path=entrance[:]
                cur=q
                while cur!=goal:
                    i=cur//5
                    if (i in chosen and len(bins[i])>=2 and
                         cur==(bins[i][0] if step==1 else bins[i][-1])
                         and rng.randrange(2)):
                        cur=bins[i][-1] if step==1 else bins[i][0]
                        path.extend([n+i,cur])
                    else:
                        cur+=step
                        path.append(cur)
                assert nx.is_simple_path(g,path)
                count+=1
            g.remove_node(a)
    return count


if __name__=="__main__":
    rng=Random(334891)
    print("proper-contact systems, prefix extensions, largest proper length:",check_entrance(rng))
    print("bounded-difference placements at preceding power:",powers())
    print("first-hit and disjoint continuation tests:",approach(rng))
    print("PASS: finite geometry and arithmetic only")
