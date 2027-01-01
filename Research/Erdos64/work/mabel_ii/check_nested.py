"""Check the entire finite construction in nested_linkage.md.

All minimum cut lattices on the small tests are obtained by enumerating R.
A separate unit capacity flow supplies the simultaneous paths. The small
maximum path packings and vertex hits use different exact optimizations.
"""
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, product
from random import Random

import networkx as nx
from check_graphs import three_connected, edge, bitlist


def check_family(G, seq, B, level, R, shared=False):
    """Every asserted lift is one actual simple path in its allowed graph."""
    seen=set()
    starts={p[0] for p,_ in seq}
    ends={p[-1] for p,_ in seq}
    assert len(starts)==len(seq) and starts<=B and not (starts & ends)
    if not shared:
        assert len(ends)==len(seq) and ends<=B
    for p,j in seq:
        assert len(set(p))==len(p)>1
        assert not (set(p[1:-1]) & (B|ends))
        assert not (seen & set(p[:-1]))
        seen.update(p[:-1])
        es=list(zip(p,p[1:]))
        assert all(y in G[x] and (x in R[j+1] or y in R[j+1]) for x,y in es)
        assert max(level.get(edge(x,y),0) for x,y in es)==j


def max_paths(X,B,fval,J):
    N=max(X)+1
    cap=defaultdict(int)
    # Signed arc flow, including undo arcs
    adj=defaultdict(list)
    source,sink=2*N,2*N+1
    def add(x,y):
        assert (x,y) not in cap
        adj[x].append(y)
        adj[y].append(x)
        cap[x,y]=1
        cap[y,x]=0
    for x in sorted(X):
        add(2*x,2*x+1)
        if x in B:
            add(source,2*x)
        for y in sorted(X[x]):
            add(2*x+1,2*y)
    arcs=dict(cap)
    active=set()
    for j in range(J,0,-1):
        for x in sorted(X):
            if fval[x]==j:
                add(2*x+1,sink)
                arcs[2*x+1,sink]=1
        while True:
            parent={source:None}
            q=deque([source])
            while q and sink not in parent:
                x=q.popleft()
                for y in adj[x]:
                    if cap[x,y] and y not in parent:
                        q.append(y)
                        parent[y]=x
            if sink not in parent:
                break
            y=sink
            while y!=source:
                x=parent[y]
                cap[x,y]-=1
                cap[y,x]+=1
                y=x
        chosen={u for u in adj[sink] if cap[sink,u]}
        assert active <= chosen
        active=chosen
    paths=[]
    for y in adj[source]:
        if cap[source,y]:
            continue
        current=[]
        while y!=sink:
            if not y%2:
                current.append(y//2)
            nxt=[z for z in adj[y] if arcs.get((y,z),0)==1 and not cap[y,z]]
            assert len(nxt)==1
            y=nxt[0]
        p=current[max(k for k,a in enumerate(current) if a in B):]
        paths.append(p)
    assert sum(map(len,paths))==len({a for p in paths for a in p})
    return paths


def cuts(X,B,fval,J,stats):
    vv=sorted(X)
    assert len(vv)<=17
    rows=[sum(1<<v for v in set(X[x])|{x}) for x in vv]
    base=sum(1<<v for v in B)
    best=[len(B)]*(J+2)
    largest=[0]*(J+2)
    def visit(i,S,C,up):
        if i<len(vv):
            visit(i+1,S,C,up)
            visit(i+1,S|(1<<vv[i]),C|rows[i],max(up,fval[vv[i]]))
        else:
            cost=(C&~S).bit_count()
            for j in range(up+1,J+2):
                if cost<best[j]:
                    best[j],largest[j]=cost,S
                elif cost==best[j]:
                    largest[j] |= S
    visit(0,0,base,0)
    R=[set(bitlist(x)) for x in largest]
    D=[B-set() for _ in R]
    for j,Q in enumerate(R[1:],1):
        D[j]=(B|{w for u in Q for w in X[u]})-Q
        assert len(D[j])==best[j] and R[j-1]<=Q and max([0]+[fval[u] for u in Q])<j
        assert R[j-1]|D[j-1]<=Q|D[j]
    stats['subsets']+=1<<len(vv)
    return R,D


def pack_hit(G,T,level,j):
    """Enumerate all T paths with an edge of level j."""
    store={}
    for x,y in combinations(sorted(T),2):
        for p in nx.all_simple_paths(G,x,y):
            if set(p[1:-1])&T:
                continue
            if any(level.get(edge(a,b))==j for a,b in zip(p,p[1:])):
                store[sum(1<<v for v in p)]=p
    @lru_cache(None)
    def pack(avail):
        ans=()
        for mask in store:
            if mask&avail==mask:
                q=(mask,)+pack(avail^mask)
                if len(q)>len(ans):
                    ans=q
        return ans
    pk=[store[x] for x in pack(sum(1<<x for x in G))]
    @lru_cache(None)
    def cover(sub):
        if not sub:
            return ()
        w=min(sub,key=int.bit_count)
        return min(((x,)+cover(tuple(t for t in sub if not t>>x & 1))
                    for x in bitlist(w)),key=len)
    S=set(cover(tuple(store)))
    assert len(S)<=2*len(pk)
    return pk,S


def run_case(G,Z,B,level,stats):
    V=set(G)-Z
    assert len(B)>=3 and B<=V
    X=G.subgraph(V).copy()
    J=max(level.values(),default=0)
    fval={x:max([0]+[level.get(edge(x,y),0) for y in G[x]]) for x in V}
    R,D=cuts(X,B,fval,J,stats)
    P=max_paths(X,B,fval,J)
    lev=[fval[p[-1]] for p in P]
    r=len(P)
    stats['cases']+=1
    stats['linkage']+=r
    stats['zero_length']+=sum(len(p)==1 for p in P)
    owner={v:i for i,p in enumerate(P) for v in p}
    b={}
    for j in range(1,J+1):
        assert len(D[j])==sum(t>=j for t in lev)
        assert all(level.get(edge(x,y),0)<=j for x in R[j+1] for y in G[x])
        for i,p in enumerate(P):
            if lev[i]<j:
                assert set(p)<=R[j]
            else:
                cut=set(p)&D[j]
                assert len(cut)==1
                t=p.index(next(iter(cut)))
                assert set(p[:t])<=R[j] and not set(p[t+1:]) & (R[j]|D[j])
                if lev[i]==j:
                    b[i]=p[t]
    prefix={i:p[:p.index(b[i])+1] for i,p in enumerate(P)}
    arms=[]
    S=set()
    matching=[]
    for j in range(1,J+1):
        high={v for v,i in owner.items() if lev[i]>j}
        K=R[j+1]-R[j]-high
        ids={i for i,t in enumerate(lev) if t==j}
        T={b[i] for i in ids}
        Y=Z|(high&(R[j+1]|D[j+1]))
        assert K&B<=T<=K
        assert all(set(G[x])<=K|Y for x in K-T)
        assert all(v in prefix[owner[v]] for v in Y-Z)
        for i in ids:
            p=P[i]
            assert set(p[p.index(b[i]):])<=K
            v=p[-1]
            assert any(level.get(edge(v,y))==j and y in K|Y for y in G[v])
        H=G.subgraph(K).copy()
        pk,hit=pack_hit(H,T,level,j)
        for q in pk:
            u,v=owner[q[0]],owner[q[-1]]
            matching.append((prefix[u][:-1]+q+prefix[v][-2::-1],j))
        S|=hit
        H.remove_nodes_from(hit)
        labels=Y|hit
        core=T-hit
        for x,y in combinations(core.copy(),2):
            for p in nx.all_simple_paths(H,x,y):
                core.update(p)
        assert all(level.get(edge(x,y),0)!=j for x,y in H.subgraph(core).edges)
        hangs={}
        for W in nx.connected_components(H.subgraph(set(H)-core)):
            tips={x for a in W for x in H[a] if x in core}
            assert len(tips)<=1
            if tips:
                hangs.setdefault(next(iter(tips)),[]).append(set(W))
        for i in ids:
            if set(P[i])&hit:
                continue
            v=P[i][-1]
            k=max(h for h,x in enumerate(P[i]) if x in core)
            x=P[i][k]
            assert set(P[i][P[i].index(b[i]):k+1])<=core
            # Search through a genuine designation to a genuine last label.
            # Retain no extra label or extra base in the passage.
            def reach():
                for W in [set()]+hangs.get(x,[]):
                    if v not in W|{x}:
                        continue
                    for z in sorted(labels):
                        ex=G.subgraph(W|{x,z})
                        for q in nx.all_simple_paths(ex,x,z):
                            if any(level.get(edge(a,d))==j for a,d in zip(q,q[1:])):
                                return q
            q=reach()
            assert q is not None
            stats["extended"]+=1
            stats["long_extension"]+=len(q)>2
            arms.append((i,P[i][:k]+q,j))
    check_family(G,matching,B,level,R)
    stats['matching']+=len(matching)
    assert len(S)<=2*len(matching)
    left=[(i,p,t) for i,p,t in arms if not (S&set(P[i]))]
    assert len(left)>=r-4*len(matching)
    simple=[(p,t) for i,p,t in left if p[-1] in S|Z]
    check_family(G,simple,B,level,R,True)
    rest=[(i,p,t) for i,p,t in left if p[-1] not in S|Z]
    assert all(owner[p[-1]]!=i and lev[owner[p[-1]]]>t for i,p,t in rest)
    if rest:
        who=sorted({i for i,p,t in rest}|{owner[p[-1]] for i,p,t in rest})
        assignments=0
        total=0
        for word in product((False,True),repeat=len(who)):
            white=set(x for x,a in zip(who,word) if a)
            kept=[(p,t) for i,p,t in rest if i in white and owner[p[-1]] not in white]
            check_family(G,kept,B,level,R,True)
            assignments+=1
            total+=len(kept)
            distinct={p[-1]:(p,t) for p,t in kept}
            uses=defaultdict(list)
            for v in distinct:
                uses[owner[v]].append(v)
            pairs=[]
            for h,sites in uses.items():
                root=P[h]
                sites.sort(key=root.index)
                assert set(sites)<=set(prefix[h])
                q,t=distinct[sites[0]]
                w=root.index(sites[0])
                pairs.append((q+root[:w][::-1],t))
                for v,y in zip(sites[1::2],sites[2::2]):
                    q,t=distinct[v]
                    u,l=distinct[y]
                    a,c=root.index(v),root.index(y)
                    pairs.append((q+root[a+1:c]+u[::-1],max(t,l)))
                    stats["on_carrier"]+=1
                    stats["mixed"]+=t!=l
            assert 2*len(pairs)>=len(distinct)
            check_family(G,pairs,B,level,R)
            stats["carrier_paths"]+=len(pairs)
            stats["repeated"]+=len(kept)>len(distinct)
        assert 4*total==assignments*len(rest)
        stats["colorings"]+=assignments


def atlas_test():
    stats=Counter()
    for G in nx.graph_atlas_g():
        if len(G)>5 or not three_connected(G):
            continue
        # All two-color assignments including missing marks on K4 and W5.
        if len(G)>4 and G.number_of_edges()!=8:
            continue
        es=[edge(x,y) for x,y in G.edges]
        Z=set(range(len(G)-3))
        B=set(G)-Z
        for word in product(range(3),repeat=len(es)):
            level={e:t for e,t in zip(es,word) if t}
            run_case(G,Z,B,level,stats)
    print("Exhaustive edge assignments",dict(sorted(stats.items())),flush=True)


def random_test():
    stats=Counter()
    rng=Random(60364)
    basic=[G for G in nx.graph_atlas_g() if three_connected(G)]
    for w in range(2500):
        if w<1000:
            G=rng.choice(basic).copy()
        else:
            n=rng.randrange(5,12)
            H=nx.gnp_random_graph(n,rng.uniform(.06,.42),seed=rng)
            # Three marked universal sites permit arbitrary interior topology.
            G=nx.disjoint_union(H,nx.complete_graph(3))
            G.add_edges_from((x,y) for x in H for y in range(n,n+3))
            assert three_connected(G)
        Z=set(rng.sample(list(G),rng.randrange(min(4,len(G)-2)))) if w<1000 else set(range(n,n+3))
        B=set(rng.sample(sorted(set(G)-Z),rng.randint(3,len(G)-len(Z))))
        test_edges=[edge(x,y) for x,y in G.edges if not {x,y}<=Z and rng.random()<(.4 if w<1000 else .14)]
        level={e:rng.randint(1,6) for e in test_edges}
        run_case(G,Z,B,level,stats)
    print("Seeded openings and marked regions",dict(sorted(stats.items())),flush=True)


def examples():
    stats=Counter()
    # High path starts at 0, ends at n+1. Escalating single-step contacts
    # at n different sites on it must be joined using different upper cuts.
    for n in range(3,8):
        H=nx.path_graph(n+2)
        B={0}
        levels={}
        for i in range(1,n+1):
            a=n+1+i
            B.add(a)
            H.add_edge(i,a)
            levels[edge(i,a)]=i
        G=nx.disjoint_union(H,nx.complete_graph(3))
        Z=set(range(len(H),len(H)+3))
        G.add_edges_from((x,y) for x in H for y in Z)
        levels[edge(n+1,len(H))]=n+1
        run_case(G,Z,B,levels,stats)
    assert stats['mixed']
    print("Designed carriers",dict(sorted(stats.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    examples()
    atlas_test()
    random_test()
