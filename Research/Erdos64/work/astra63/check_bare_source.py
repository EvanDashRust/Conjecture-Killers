"""Controls for the source orientation, root forest and seven-circuit tests."""
from collections import Counter
from itertools import combinations,product
from random import Random

def powers_ok(L,w):
    D=1<<(L.bit_length()-1)
    return L>D and 2*L-w<2*D


def random_instance(n,rng):
    G=[{} for _ in range(n)]
    E=list(combinations(range(n),2))
    rng.shuffle(E)
    def bad(x,y,lo,s,visited):
        if x==y:
            return not powers_ok(lo,s)
        return any(bad(z,y,lo+p,s+(1 if p==1 else -1),visited|{z}) for z,p in G[x].items() if z not in visited)
    for u,v in E[:2*n]:
        p=rng.choice((1,1,1,1,2,3,5,9,17))
        if not bad(u,v,p,1 if p==1 else -1,{u}):
            G[u][v]=G[v][u]=p
    return G


def arcs(G,ignore):
    E={(x,y)for x,D in enumerate(G) for y in D if x not in ignore or y not in ignore}
    return {(x,y):{(y,z) for z,q in G[y].items()
                     if z!=x and y not in ignore and max(q,G[y][x])>1} for x,y in E}


def cut_states(A,Y):
    # Vertex splitting for unit vertex capacities on oriented edge states.
    Q={}
    def put(u,v,w=10**6):
        Q.setdefault(u,{})[v]=w
        Q.setdefault(v,{})[u]=0
    for e,V in A.items():
        put((e,0),(e,1),1)
        if e[0] in Y:put('source',(e,0))
        if e[1] in Y:put((e,1),'target')
        for f in V:put((e,1),(f,0))
    value=0
    while True:
        walk=['source']; used={'source':None}
        for v in walk:
            for w,cap in Q.get(v,{}).items():
                if cap>0 and w not in used:
                    walk.append(w);used[w]=v
        if 'target' not in used:
            cut=[e for e in A if (e,0) in used and (e,1) not in used]
            assert len(cut)==value
            return cut
        value+=1
        w='target'
        while w!='source':
            v=used[w];Q[v][w]-=1;Q[w][v]+=1;w=v


def orient(G,T,Y=frozenset()):
    A=arcs(G,Y)
    outgoing={e for e in A if e[0] in Y}
    for e in A:
        if e[1] in Y:A[e]|=outgoing
    D=Counter(v for W in A.values() for v in W)
    q=sorted(x for x in A if not D[x])
    for x in q:
        for y in sorted(A[x]):
            D[y]-=1
            if D[y]==0:q.append(y)
    assert len(q)==len(A)
    r={x:i for i,x in enumerate(q)}
    E={(u,v)for u,v in A if r[u,v]>r[v,u]}
    assert outgoing<=E
    parent={}
    for x,H in enumerate(G):
        if x in T:continue
        exits=[y for y in H if (x,y) in E]
        y=max(exits,key=lambda v:H[v])
        parent[x]=y
        for z in H:
            if (z,x) in E:
                assert z!=y and max(H[y],H[z])>1
    R=[]
    for x in range(len(G)):
        path=[x]
        while path[-1] not in T:
            v=parent[path[-1]]
            assert v not in path;path.append(v)
        R.append(path[-1])
    labels=Counter()
    for u,v in E:
        if parent.get(u)==v:continue
        assert R[u]!=R[v]
        labels[tuple(sorted((R[u],R[v])))]+=1
    assert not labels or max(labels.values())<=2
    if Y:
        pairs=[(u,R[v]) for u,v in outgoing if v not in T]
        assert all(z in T-Y for u,z in pairs)
        assert len(set(pairs))==len(pairs)
        return len(pairs)
    return sum(labels.values())


def controls():
    rng=Random(88439)
    counts=Counter()
    for _ in range(900):
        n=rng.randrange(6,19)
        G=random_instance(n,rng)
        S={u for u,H in enumerate(G) if len(H)<3 or max(H.values())==1}
        counts["graphs"]+=1
        counts["nonterminal"]+=n-len(S)
        counts["bare_excess"]+=sum(1 for u,H in enumerate(G) if u not in S and sum(p==1 for p in H.values())>2*sum(p>1 for p in H.values()))
        counts["ordinary_links"]+=orient(G,S)
        Y=S|{x for x in range(n) if rng.randrange(10)==0}
        cut=cut_states(arcs(G,Y),Y)
        counts["cut_states"]+=len(cut)
        Z=set()
        for x,y in cut:
            if y in G[x]:del G[x][y];del G[y][x]
            Z.update({x,y}-Y)
        counts["special_links"]+=orient(G,Y|Z,Y)
    print(dict(counts))

def star_controls():
    # High-degree failure of directly comparing the Y–Y flow with
    # boundary mass. A single heavy edge joins two large stars.
    for k in (2,8,64):
        G=[{} for _ in range(2*k+2)]
        for j in range(2*k):
            x=2*k+(j%2)
            G[j][x]=G[x][j]=1
        G[2*k][2*k+1]=G[2*k+1][2*k]=5
        Y=set(range(2*k))
        assert len(cut_states(arcs(G,Y),Y))==2
    print("star tests: crossing edge counts 4,16,128 all have directed rank 2")


def ultrametric():
    edges=list(combinations(range(4),2))
    C=[s for s in range(1,64) if all(sum(i in e and s>>k&1 for k,e in enumerate(edges))%2==0 for i in range(4))]
    assert len(C)==7
    assert all(i^j in C and i&j for i,j in combinations(C,2))
    cnt=Counter()
    for heights in product((1,2,4),repeat=7):
        D=dict(zip(C,heights))
        if any(D[i^j]>max(D[i],D[j]) for i,j in combinations(C,2)):continue
        a=sum(v if i.bit_count()==3 else -v for i,v in D.items())
        assert a>=min(heights)
        cnt["ultrametric_assignments"]+=1
    print(dict(cnt))


if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    ultrametric()
    controls()
    star_controls()
