"""Metric checks and adversarial controls for all_t_gate.md.

This tests actual unweighted simple paths in the failed tree, not a putative
minimum counterexample. The flags and cutoffs are artificial.
"""
from itertools import combinations, product
from random import Random


def graph(n,edges):
    G=[set() for _ in range(n)]
    for x,y in edges:
        G[x].add(y)
        G[y].add(x)
    return G


def two_connected(G):
    if min(map(len,G))<2:
        return False
    for omitted in range(len(G)):
        seen={omitted, int(omitted==0)}
        stack=[int(omitted==0)]
        while stack:
            j=stack.pop()
            for k in G[j]-seen:
                stack.append(k)
                seen.add(k)
        if len(seen)<len(G):
            return False
    return True


def paths(G,u):
    E=[set() for _ in G]
    cycles=set()
    def visit(v,seen):
        E[v].add(len(seen)-1)
        if len(seen)>=3 and u in G[v]:
            cycles.add(len(seen))
        for w in G[v]-seen:
            visit(w,seen|{w})
    visit(u,{u})
    return E,cycles


def examine_blocks():
    stats=[]
    supply=[]
    for n in range(3,7):
        pairs=list(combinations(range(n),2))
        count=usable=exact=0
        for mask in range(1<<len(pairs)):
            if mask.bit_count()<n:
                continue
            G=graph(n,[e for i,e in enumerate(pairs) if mask>>i&1])
            if not two_connected(G):
                continue
            count+=1
            E=[]
            cyclic=set()
            for u in range(n):
                rows,H=paths(G,u)
                E.append(rows)
                cyclic |= H
            if 4 in cyclic:
                continue
            usable+=1
            c=max(cyclic)
            for u in range(n):
                constant=[]
                for t in range(n):
                    if t==u:
                        continue
                    assert c<=2*max(E[u][t]) and max(E[u][t])<=c*c
                    if len(E[u][t])==1:
                        constant.append(t)
                assert len(constant)<=1
                exact+=len(constant)
            supply.append((G,c,E[0]))
        stats.append((n,count,usable,exact))
    print("order, 2-connected, square-free, ordered exact pairs",stats)
    return supply


def glued_test(seed,supply):
    rng=Random(seed)
    initial=rng.randrange(4)
    G=[set()]
    predicted=[{0}]
    parents=[None]
    C=[]
    blocks=[]
    for _ in range(3+rng.randrange(6)):
        u=rng.randrange(len(G))
        k=len(G)
        if rng.randrange(2):
            H,c,menus=rng.choice(supply)
        else:
            H,c,menus=[{1},{0}],1,[{0},{1}]
        labels=[u]+list(range(k,k+len(H)-1))
        idx=len(blocks)
        for v in range(1,len(H)):
            G.append(set())
            predicted.append({a+b for a in predicted[u] for b in menus[v]})
            parents.append(idx)
        for i,adj in enumerate(H):
            for j in adj:
                G[labels[i]].add(labels[j])
        C.append(c)
        blocks.append((u,labels))
    # May use several block children at the very same vertex.
    arrivals=[initial+max(predicted[u]) for u,labels in blocks]
    P=max(a+c for a,c in zip(arrivals,C))
    leaves=[i for i,(u,labels) in enumerate(blocks)
            if not any(v in labels[1:] for v,z in blocks)]
    heavy=max(leaves,key=lambda i:arrivals[i]+C[i])
    assert arrivals[heavy]+C[heavy]>=P/2
    from_root=paths(G,0)[0]
    assert from_root==predicted
    assert max(min(row)+initial for row in predicted)<=P
    assert max(max(row)+initial for row in predicted)<=2*P*P+initial
    for v in rng.sample(range(len(G)),min(len(G),4)):
        actual=paths(G,v)[0]
        assert max(map(max,actual))<=4*P*P
    for terminal in blocks[heavy][1][1:]:
        chain=[]
        w=terminal
        while w:
            i=parents[w]
            u=blocks[i][0]
            chain.append((i,w))
            w=u
        assert sum(C[i] for i,w in chain)<=2*P
        for tau in range(2,1+P//2):
            late=[(i,w) for i,w in chain if arrivals[i]+C[i]>=tau]
            if any(len(predicted[w])!=len(predicted[blocks[i][0]])
                   for i,w in late[1:]):
                continue
            top=C[heavy]
            row=predicted[terminal]
            assert max(row)>=P/2-initial
            assert max(row)-min(row)<=tau+tau*tau+top*top
    return len(G)


def distinct_scales():
    # An x,y arc pair through a triangle in one child, and a long bare
    # route to the global auxiliary module on a different branch.
    for n in (7,64,256):
        G=graph(n+4,[(0,1),(1,2),(2,3),(3,1)]
                +[(1,4)]+[(i,i+1) for i in range(4,n+3)])
        E=paths(G,0)[0]
        assert E[2]=={2,3}
        assert min(E[-1])==n+1
        assert min(paths(G,2)[0][-1])==n+1
        print("sibling stem",n,"local maximum",max(E[2]),
              "nearest global arm base",min(E[-1]))


def odd_obstruction():
    # A genuine diameter-seven terminal pair with no gcd-one-or-two menu.
    # A five-edge approach leads to the near corner of a 9-cycle.
    for n in (33,257):
        ring=list(range(5,14))
        edges=[(j,j+1) for j in range(5)]+list(zip(ring,ring[1:]+ring[:1]))
        # Terminal D at 6, and a remote arm base after N steps from 5.
        edges.extend([(6,14),(5,15)]+[(i,i+1) for i in range(15,n+14)])
        G=graph(n+15,edges)
        E=paths(G,0)[0]
        assert E[14]=={7,14}
        assert min(E[-1])==n+5
        assert min(paths(G,14)[0][-1])==n+2
        print("modulo-seven control",sorted(E[14]),"global distances",n+5,n+2)


if __name__=="__main__":
    assert __debug__
    supply=examine_blocks()
    sizes=[glued_test(i,supply) for i in range(400)]
    print("glued systems, total vertices, maximum order",len(sizes),sum(sizes),max(sizes))
    distinct_scales()
    odd_obstruction()
