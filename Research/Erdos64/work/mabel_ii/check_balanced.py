"""Balanced-support, signed projection and genuine parity arithmetic checks.
Use integer edge lengths and verify all vertices of every lifted cycle.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

from check_graphs import circuits, mask_edges, edge, bitlist


def parity_verifier(G):
    assert not list(nx.isolates(G))
    assert not nx.has_bridges(G)
    color={}
    for v in G:
        if v in color:
            continue
        color[v]=0
        todo=[v]
        while todo:
            x=todo.pop()
            for y,row in G[x].items():
                val=(color[x]+row["cost"])%2
                if y not in color:
                    color[y]=val
                    todo.append(y)
                assert val==color[y]


def signed_graphs():
    cnt=good=0
    high=0
    for G in nx.graph_atlas_g():
        if not G or len(G)>6 or not nx.is_connected(G):
            continue
        es=mask_edges(G)
        # Work modulo switching. Tree edges have bit zero.
        tree={edge(*r) for r in nx.dfs_edges(G)}
        chords=[i for i,e in enumerate(es) if e not in tree]
        cs=circuits(G,es)
        for sig in range(1<<len(chords)):
            cnt+=1
            signs=sum(1<<chords[i] for i in bitlist(sig))
            if any(not ((c&signs).bit_count()&1) for c in cs):
                continue
            good+=1
            assert max(nx.core_number(G).values())<=2
            assert len(es)<=2*len(G)
            high=max(high,len(es))
    # No three parallel links can all have different signs.
    for x in product(range(2),repeat=3):
        assert any(x[i]==x[j] for i,j in combinations(range(3),2))
    print("Signed connected supports",cnt,"all circuits odd",good,
          "largest all-odd size",high)


def selected(G,pieces,links,stats):
    # An input link is a simple path with fixed integer cost per edge.
    # Correlated choices of bits by sequential conditional expectation.
    root={x:i for i,p in enumerate(pieces) for x in p}
    phase={}
    for i,p in enumerate(pieces):
        phase[p[0]]=0
        for x,y in zip(p,p[1:]):
            phase[y]=(phase[x]+G[x][y]['cost'])%2
    by=[[] for _ in pieces]
    for p in links:
        i,j=root[p[0]],root[p[-1]]
        assert i!=j
        r=phase[p[0]]^phase[p[-1]]
        for a,b in zip(p,p[1:]):
            r^=G[a][b]['cost']&1
        by[max(i,j)].append((min(i,j),r,p))
    bits={}
    keep=[]
    for i,ls in enumerate(by):
        yes=[p for j,r,p in ls if bits[j]^r]
        bits[i]=int(2*len(yes)>len(ls))
        keep.extend(p for j,r,p in ls if (bits[j]^r)==bits[i])
    assert 2*len(keep)>=len(links)
    W=nx.Graph()
    for p in pieces+keep:
        for a,b in zip(p,p[1:]):
            W.add_edge(a,b,**G[a][b])
    W.remove_edges_from(list(nx.bridges(W)))
    W.remove_nodes_from(list(nx.isolates(W)))
    ok=0
    for p in links:
        statuses={W.has_edge(a,b) for a,b in zip(p,p[1:])}
        assert len(statuses)==1
        ok+=True in statuses
    assert ok>=len(keep)-len(pieces)+1
    if ok:
        parity_verifier(W)
    stats['retained']+=ok
    stats['links']+=len(links)
    stats['bridges_lost']+=len(keep)-ok
    return ok


def private(G,path,rng):
    for a,b in zip(path,path[1:]):
        assert not G.has_edge(a,b) and a!=b
        G.add_edge(a,b,cost=rng.randrange(1,5))


def split(p,hit):
    out=[]
    row=[]
    for x in p:
        if x in hit:
            if row:
                out.append(row)
                row=[]
            out.append([x])
        else:
            row.append(x)
    if row:
        out.append(row)
    return out


def selection():
    rng=Random(40201)
    stats=Counter()
    for n in range(9,120):
        for mode in range(6):
            G=nx.Graph()
            N=2*n
            p=list(range(N))
            private(G,p+[0],rng)
            if mode not in (1,3) and sum(x["cost"] for a,b,x in G.edges(data=True))%2:
                G[N-1][0]["cost"]+=1
            oldodd=sum(x["cost"] for a,b,x in G.edges(data=True))%2
            if mode==0:
                # Alternating disjoint changes along a single old cycle.
                ends=[(2*i,2*i+1) for i in range(n)]
            elif mode==1:
                ends=[(i,n+i) for i in range(n)]
            elif mode==2:
                ends=[(i,N-1) for i in range(n)]
            else:
                starts=set(rng.sample(p,n))
                ends=[(x,rng.choice(sorted(set(p)-starts))) for x in starts]
            links=[]
            spans=[]
            for i,(x,y) in enumerate(ends):
                x,y=sorted([x,y])
                q=[x]+[(i,j) for j in range(rng.randint(1,6))]+[y]
                private(G,q,rng)
                links.append(q)
                spans.append((y,x,i))
            pack=[]
            hit=[]
            for y,x,i in sorted(spans):
                if not hit or x>hit[-1]:
                    pack.append(links[i])
                    hit.append(y)
            assert all(any(x<=z<=y for z in hit) for y,x,i in spans)
            pieces=split(p,set(hit))
            loss=selected(G,pieces,links,stats)
            if 16*len(hit)<len(links):
                assert loss>=n/2-2*len(hit)
                stats["stab_branch"]+=1
            else:
                stats["span_branch"]+=1
            # Verify all alternatives, including a correction when C was odd.
            parity=oldodd
            for q in pack:
                for x,y in zip(q,q[1:]):
                    parity^=G[x][y]['cost']&1
                for x in range(q[0],q[-1]):
                    parity^=G[x][x+1]['cost']&1
            if parity and oldodd:
                G[pack[-1][0]][pack[-1][1]]['cost']+=1
                stats["correction"]+=1
            elif parity:
                # Roll back one change of odd difference.
                for i,q in enumerate(pack):
                    s=sum(G[x][y]['cost'] for x,y in zip(q,q[1:]))
                    t=sum(G[x][x+1]['cost'] for x in range(q[0],q[-1]))
                    if (s-t)&1:
                        pack.pop(i)
                        break
                else:
                    raise AssertionError("no parity correction")
                stats["rollback"]+=1
            seq=[]
            a=0
            for q in pack:
                seq+=list(range(a,q[0]))+q
                a=q[-1]+1
            seq+=list(range(a,N))
            assert len(set(seq))==len(seq)
            seq.append(0)
            W=G.edge_subgraph(list(zip(seq,seq[1:]))).copy()
            assert nx.is_connected(W) and all(d==2 for x,d in W.degree)
            parity_verifier(W)
            stats["cycles"]+=1
    # Repeated external labels need no new endpoint per link.
    for n in range(16,190):
        G=nx.Graph()
        X=list(range(n))
        Y=[('hub',i) for i in range(n//16)]
        private(G,X,rng)
        links=[]
        for i in X:
            q=[i,('arm',i),Y[i%len(Y)]]
            private(G,q,rng)
            links.append(q)
        got=selected(G,[X]+[[y] for y in Y],links,stats)
        assert got>=n/2-len(Y)
        stats['external']+=1
    print("Constructed supports",dict(sorted(stats.items())))


def parity_sums():
    # Both nominal endpoints can be absent. Missing members of the prescribed
    # parity are counted separately from parity rounding at the two ends.
    lists=[]
    for l,u in [(7,35),(10,47),(11,48)]:
        for r in (0,1):
            prices=[x for x in range(l,u+1) if x%2==r]
            for j in range(2):
                for omit in combinations(prices,j):
                    lists.append((l,u,r,set(prices)-set(omit)))
    pairs=even=hits=miss=0
    for l,u,r,A in lists:
        for a,b,t,B in lists:
            S={x+y for x in A for y in B}
            pairs+=1
            assert all(x in S for x in range(l+a+8,u+b-7) if (x-r-t)%2==0)
            for cost in range(1,6):
                got=any((1<<k)-cost in S for k in range(3,8))
                if (r+t+cost)%2==0:
                    assert got
                    even+=1
                else:
                    assert not got
                    miss+=1
                hits+=got
    assert miss and hits==even
    print("Parity sums",pairs,"even lifts hitting a power",even,"odd misses",miss)


if __name__=="__main__":
    assert __debug__
    signed_graphs()
    selection()
    parity_sums()
