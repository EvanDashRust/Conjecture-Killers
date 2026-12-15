"""Exact arithmetic, physical linkage, and residue controls for the merge theorem."""
from itertools import combinations,product
from multiport_even_states import profiles,summary
from multiport_kill_test import path_masks


def make(n, edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    return adj


def charge(menu,turns):
    return max(menu)-2*min(menu)-turns


sharp=make(7,[(0,5),(0,6),(1,3),(1,6),(2,4),(2,5),(3,4),(3,6),(4,5)])
triangle=make(3,[(0,1),(1,2),(2,0)])
tiles=[(triangle,(0,1,2)),(sharp,(0,1,2)),(sharp,(0,2,1)),(sharp,(1,2,0))]


def menus(tile):
    a,(l,r,s)=tile
    return [sorted({p.bit_count()-1 for p in path_masks(a,x,y)}) for x,y in [(l,r),(r,s),(l,s)]]
catalog=list(map(menus,tiles))


def ring(pattern):
    n=len(pattern)
    traces={}
    for bits in product(range(2),repeat=n):
        U=tuple(i for i in range(n) if bits[i-1]!=bits[i])
        if not U:
            continue
        lo=hi=sum(bits)
        for i,tile in enumerate(pattern):
            left,right=bits[i-1],bits[i]
            if left or right:
                m=catalog[tile][0 if left and right else (1 if right else 2)]
                lo+=min(m)
                hi+=max(m)
        pairing=[]
        for i in U:
            if bits[i]:
                j=(i+1)%n
                while bits[j]:
                    j=(j+1)%n
                pairing.append(tuple(sorted((i,j))))
        ranges=traces.setdefault(U,{})
        key=tuple(sorted(pairing))
        old=ranges.get(key,(lo,hi))
        ranges[key]=(min(lo,old[0]),max(hi,old[1]))
    return traces


def check_bound(pattern,groups):
    n=len(pattern)
    traces=ring(pattern)
    A=n+sum(min(catalog[t][0]) for t in pattern)
    B=n+sum(max(catalog[t][0]) for t in pattern)
    observed=0
    count=1
    for U,states in traces.items():
        if any(len(set(U)&set(G))%2 for G in groups):
            continue
        observed+=max(b-2*a-len(U)//2 for a,b in states.values())
        count+=1
    assert count==1<<(n-len(groups))
    old4=sum(charge(m,1) for t in pattern for m in catalog[t])
    H=sum((len(G)-1)**2//4 for G in groups)
    assert 4*observed-count*old4 >= 2*(H*(B+2*A)-(B-2*A))
    return 4*observed-count*old4 == 2*(H*(B+2*A)-(B-2*A))


def compare_physical(pattern):
    adj=[]
    labels=[]
    for t in pattern:
        a,ends=tiles[t]
        offset=len(adj)
        labels.append(tuple(offset+i for i in ends))
        adj.extend([{offset+v for v in row} for row in a])
    for i,(_,r,_) in enumerate(labels):
        l=labels[(i+1)%len(labels)][0]
        adj[r].add(l)
        adj[l].add(r)
    ports,states,cycles=profiles(adj)
    assert tuple(s for l,r,s in labels)==ports
    for U,by_matching in ring(pattern).items():
        true=states[tuple(ports[i] for i in U)]
        got={}
        for mat,vecs in true.items():
            key=tuple((ports.index(a),ports.index(b)) for a,b in mat)
            costs=list(map(sum,vecs))
            got[key]=min(costs),max(costs)
        assert got==by_matching
    return len(adj),sorted(cycles)


def dfs_linkages(adj,active):
    if not active:
        return {():{()}}
    s,*others=active
    out={}
    for ti,t in enumerate(others):
        out_pair=(s,t)
        rest=others[:ti]+others[ti+1:]
        for used in set(path_masks(adj,s,t)):
            if any(used>>v & 1 for v in rest):
                continue
            smaller=[set() if used>>v & 1 else {w for w in n if not used>>w & 1} for v,n in enumerate(adj)]
            for mat,vectors in dfs_linkages(smaller,rest).items():
                out.setdefault((out_pair,)+mat,set()).update((used.bit_count()-1,)+v for v in vectors)
    return out


def six_port():
    edges=[(0,1),(0,4),(0,7),(1,2),(1,6),(2,3),(2,9),(3,8),(3,9),(4,5),(5,6),(7,8)]
    a=make(10,edges)
    ports,states,cycles=profiles(a)
    for n in range(0,len(ports)+1,2):
        for U in combinations(ports,n):
            assert states[U]==dfs_linkages(a,list(U))
    assert cycles=={3,5,6,7,9,10}
    assert summary(states)==({0:0,2:29,4:-25,6:-7},False,True)
    # Realize this same shore in a simple 3-connected cubic host.
    host=make(16,edges+[(10+i,10+(i+1)%6) for i in range(6)]+[(v,10+i) for i,v in enumerate(ports)])
    assert all(len(a)==3 for a in host)
    for cuts in combinations(range(len(host)),2):
        seen=set(cuts)
        start=next(i for i in range(len(host)) if i not in seen)
        seen.add(start)
        stack=[start]
        while stack:
            for v in host[stack.pop()]-seen:
                stack.append(v)
                seen.add(v)
        assert len(seen)==len(host)
    return ports,summary(states),sorted(cycles)


if __name__=="__main__":
    groups=[[(0,1,2,3)],[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
    cases=ties=0
    for pattern in product(range(4),repeat=4):
        for ext in groups:
            ties+=check_bound(pattern,ext)
            cases+=1
    print("four-port orientation and exterior laws",cases,"equalities",ties)
    for n in range(3,9):
        split=[tuple(range(n))]
        if n>=5:
            split=[tuple(range(0,n,2)),tuple(range(1,n,2))]
        for seq in [(i%4 for i in range(n)),(i//2%4 for i in range(n))]:
            check_bound(tuple(seq),split)
    print("physical four-port profiles verified",[(p,compare_physical(p)) for p in [(0,0,0,0),(0,1,2,0),(1,2,3,1)]])
    print("six-port independent edge-state and path-packing check",six_port())
