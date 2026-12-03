"""Check the asymmetric theta menu, its literal low-degree calibration and its closure."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import cycles_paths, dyadic
from joint_ring_barrier import small_pads


def verify():
    S={2,3,13,15,16}
    def chain(a,b,k):
        nonlocal order
        sites=[a,*range(order,order+k-1),b]
        order+=k-1
        edges.extend(zip(sites,sites[1:]))
    order=4;edges=[]
    chain(0,1,2);chain(0,2,1);chain(3,1,1)
    for k in [1,11,13,14]:chain(2,3,k)
    assert {c.bit_count() for c in cycles_paths(order,edges,(0,1))}==S
    assert not any(dyadic(c.bit_count()) for c in cycles_paths(order,edges))
    used=Counter(v for e in edges for v in e)
    assert used[0]==used[1]==2 and sum(v==2 for v in used.values())>2
    sums=[{0}]
    misses=[]
    for p in range(1,11):
        sums.append({a+b for a in sums[-1] for b in S})
        misses.extend((p,q) for q in range(p+3) if not any(dyadic(n+q) for n in sums[p]))
    assert misses==[(3,5)] and sums[10]==set(range(20,161))
    pads={tuple(sorted(vals)) for _,_,vals in small_pads()}
    assert all(any(dyadic(a+b+h) for a in S for b in vals) for vals in pads for h in range(3))
    assert all(not any(dyadic(n+h) for n in sums[p]) for p,h in [(2,5),(3,5),(3,6)])
    # Use the actual calibration as four private copies, reproducing the physical theta.
    block_edges=edges.copy();block_order=order;edges=[];order=2
    def copy_chain(count,extra):
        nonlocal order
        v=0
        for i in range(count):
            start=order;order+=block_order
            edges.extend((a+start,b+start) for a,b in block_edges)
            edges.append((v,start));v=start+1
        chain(v,1,1+extra)
    copy_chain(1,0);copy_chain(2,0);copy_chain(1,1)
    # Enumerate on the reduced weighted graph to avoid redundant chains of degree two.
    adj=[{} for _ in range(order)]
    for i,(a,b) in enumerate(edges):adj[a][i]=b;adj[b][i]=a
    split={v for v in range(order) if len(adj[v])!=2};used_edges=set();core=[];weights=[]
    for v in sorted(split):
        for eid,w in adj[v].items():
            if eid in used_edges:continue
            used_edges.add(eid);dist=1
            while w not in split:
                eid,w=next((j,z) for j,z in adj[w].items() if j!=eid)
                used_edges.add(eid);dist+=1
            core.append((v,w));weights.append(dist)
    # cycles_paths enumerates length >=3 on a simple core. Parallel pairs are length-two
    # skeleton circuits and supply additional simple physical cycles.
    lengths={sum(w for i,w in enumerate(weights) if c>>i&1) for c in cycles_paths(order,core)}
    lengths.update(weights[i]+weights[j] for i,j in combinations(range(len(core)),2) if set(core[i])==set(core[j]))
    assert lengths and not any(map(dyadic,lengths))
    print('ordinary ring misses through 10 donors including the two-extra offset:',misses)
    print('distinct archived port-pair pads:',len(pads),'at all three offsets')
    print('calibration pole order:',block_order,'theta order:',order,'physical cycle lengths:',sorted(lengths))
    S={3,4,7,14,15};sums=[{0}];misses=[]
    for p in range(1,8):
        sums.append({a+b for a in sums[-1] for b in S})
        misses.extend((p,q) for q in range(p+3) if not any(dyadic(n+q) for n in sums[p]))
    assert misses==[(1,3)] and sums[7]==set(range(21,106))
    assert all(any(dyadic(a+b+h) for a in S for b in vals) for vals in pads for h in range(3))
    assert not any(dyadic(x+q) for p,q in [(1,3),(1,6),(2,7)] for x in sums[p])
    order=4;edges=[]
    chain(0,1,3);chain(0,2,1);chain(3,1,1)
    for k in [2,5,12,13]:chain(2,3,k)
    assert {c.bit_count() for c in cycles_paths(order,edges,(0,1))}==S
    assert not any(dyadic(c.bit_count()) for c in cycles_paths(order,edges))
    print('second calibration order:',order,'only pre-interval residual:',misses)


if __name__=='__main__':verify()
