"""Controls of topology at short sample lengths, and separate large budgets."""
from collections import Counter
from itertools import combinations


def sample(s, L, D, triangles, C):
    G=[]
    def new():
        G.append(set())
        return len(G)-1
    def edge(a,b):
        G[a].add(b)
        G[b].add(a)
    def leaf_tree(leaves):
        if len(leaves)==1:
            return leaves[0]
        a=new()
        m=len(leaves)//2
        edge(a,leaf_tree(leaves[:m]))
        edge(a,leaf_tree(leaves[m:]))
        return a
    h=5*L+(s-1)*D+3*L+10*L+1
    y=0
    rim=[new() for _ in range(h+10*L+1)]
    for i in rim:
        edge(i,rim[i-1])
    xs=[5*L+i*D+(3*L if i else 0) for i in range(s)]
    extra=[5*L+3*i for i in range(1,L+1)]
    p0=h-1-5*L
    q0=h+1+5*L
    for i in rim:
        if i not in xs+extra+[p0,q0] and i!=h:
            edge(i,h)
    edge(h-1,q0)
    edge(h+1,p0)
    As=[]
    for x in xs+extra:
        P=[x]+[new() for _ in range(L-1)]+[y]
        for v,w in zip(P,P[1:]):
            edge(v,w)
        if x in xs:
            As.append(P[1])
        for v in P[1:-1]:
            if v not in As:
                edge(v,h)
        if triangles:
            v=P[2]
            old=(P[1],P[3],h)
            a,b=new(),new()
            for u in old:
                G[u].remove(v)
                G[v].remove(u)
            edge(a,b)
            edge(b,v)
            edge(v,a)
            for u,z in zip((v,a,b),old):
                edge(u,z)
    leaves=[]
    for x,z in combinations(As,2):
        a=new()
        edge(x,a)
        edge(z,a)
        leaves.append(a)
    m=len(leaves)//2
    r,q=leaf_tree(leaves[:m]), leaf_tree(leaves[m:])
    assert [v for v,X in enumerate(G) if len(X)<3] == [r,q]
    small=[r,q]
    d=list(map(len,G))
    deleted=set()
    for v in small:
        if v in deleted:
            continue
        deleted.add(v)
        for w in G[v]:
            d[w]-=1
            if d[w]<3:
                small.append(w)
    assert len(deleted)==len(G)
    edge(r,q)
    for a,b in combinations(range(len(G)),2):
        banned={a,b}
        root=next(v for v in range(3) if v not in banned)
        q0=[root]
        checked={a,b,root}
        for x in q0:
            for z in G[x]:
                if z not in checked:
                    checked.add(z)
                    q0.append(z)
        assert len(checked)==len(G)
        C["two_vertex_deletions"]+=1
    assert h in G[y] and h in G[2] and 1 in G[y] and 1 in G[2]
    C["scaled_constructions"]+=1


if __name__=="__main__":
    C=Counter()
    for flag in (False, True):
        sample(4,5,4,flag,C)
    for s in range(5,501):
        L=s**4
        D=10*s*s
        assert 4*(L+2)+2*s*s<5*L-1
        assert D-1>2*s*s
        assert 28*L+(s-1)*D+2 <= 31*L
        assert 2*(s*(s-1)//2)-2+s < 2*s*s
        C["rim_allowances"]+=1
    for k,v in sorted(C.items()):
        print(k,v)
