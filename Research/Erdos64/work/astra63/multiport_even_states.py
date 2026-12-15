"""All realizable socket matchings and length vectors in a subcubic physical graph.

Enumerate every edge set with even degrees off the sockets. Delete closed
components, then read each actual path. No pairwise menu independence is used.
"""
from collections import defaultdict
from itertools import combinations
from math import gcd


def profiles(adj, marked=None):
    n=len(adj)
    edges=[(i,j) for i in range(n) for j in sorted(adj[i]) if i<j]
    ports=tuple(i for i in range(n) if len(adj[i])==2) if marked is None else tuple(sorted(marked))
    assert all(len(adj[v])==2 for v in ports)
    assert all(len(a) in (2,3) for a in adj)
    mask_index={e:1 << k for k,e in enumerate(edges)}
    root=ports[0]
    paths={root:0}
    stack=[root]
    while stack:
        u=stack.pop()
        for v in sorted(adj[u]):
            if v not in paths:
                paths[v]=paths[u]^mask_index[tuple(sorted((u,v)))]
                stack.append(v)
    assert len(paths)==n
    basis=[paths[i]^paths[j]^mask_index[i,j] for i,j in edges]
    basis=[x for x in basis if x]+[paths[t] for t in ports[1:]]
    assert len(basis)==len(edges)-n+len(ports)
    states=defaultdict(lambda:defaultdict(set))
    circuits=set()
    mask=0
    for sweep in range(1<<len(basis)):
        if sweep:
            mask^=basis[(sweep & -sweep).bit_length()-1]
        neighbors=[[] for _ in adj]
        used=mask
        while used:
            bit=used & -used
            i,j=edges[bit.bit_length()-1]
            neighbors[i].append(j)
            neighbors[j].append(i)
            used-=bit
        U=tuple(i for i in ports if len(neighbors[i])==1)
        taken=set()
        pairing=[]
        vector=[]
        for s in U:
            if s in taken:
                continue
            taken.add(s)
            prev=-1
            v=s
            length=0
            while True:
                opts=[w for w in neighbors[v] if w!=prev]
                if not opts:
                    break
                assert len(opts)==1
                prev,v=v,opts[0]
                taken.add(v)
                length+=1
            pairing.append((s,v))
            vector.append(length)
        states[U][tuple(pairing)].add(tuple(vector))
        if not U:  # every simple cycle occurs for its own edge set
            for i,nb in enumerate(neighbors):
                if nb and i not in taken:
                    seen={i}
                    st=[i]
                    while st:
                        for w in neighbors[st.pop()]:
                            if w not in seen:
                                st.append(w)
                                seen.add(w)
                    taken.update(seen)
                    circuits.add(len(seen))
    assert len(states)==1<<(len(ports)-1)
    return ports,states,circuits


def summary(states):
    scores=defaultdict(int)
    complete=primitive=True
    for U, possible in states.items():
        values=[]
        for mat,vectors in possible.items():
            lengths={sum(v) for v in vectors}
            a,b=min(lengths),max(lengths)
            values.append(b-2*a-len(mat))
            if len(U)==2:
                complete &= len(lengths)==b-a+1
                primitive &= gcd(*(i-a for i in lengths))==1
        scores[len(U)] += max(values)
    return dict(sorted(scores.items())),complete,primitive


def theta(lengths):
    n=sum(lengths)-1
    g=[set() for _ in range(n)]
    start=2
    for ell in lengths:
        path=[0,*range(start,start+ell-1),1]
        start+=ell-1
        for u,v in zip(path,path[1:]):
            g[u].add(v)
            g[v].add(u)
    return g


if __name__=="__main__":
    for ls in [(1,2,4),(2,3,4),(1,2,5),(1,2,9),(1,3,6),(2,3,6),(1,2,10)]:
        ports,states,cycles=profiles(theta(ls))
        print(ls, "ports",len(ports),"cycle lengths",sorted(cycles),summary(states))
