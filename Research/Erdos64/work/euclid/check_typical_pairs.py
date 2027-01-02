"""Adaptive doubling of endpoints, disjoint first approaches and target charges."""
from collections import Counter
from itertools import combinations,product
from random import Random
import networkx as nx


def balanced(X, bound, cnt):
    depth=0
    left=set(X)
    while True:
        todo=[a for a in nx.connected_components(X.subgraph(left)) if len(a)>bound]
        if not todo:
            break
        depth+=1
        assert len(todo)*bound<=len(left)
        for a in todo:
            Y=X.subgraph(a)
            root=min(a)
            T=nx.dfs_tree(Y,root).to_undirected()
            # Move into a heavy component until there is none.
            u=root
            while True:
                big=next((part for part in nx.connected_components(T.subgraph(a-{u}))
                          if 2*len(part)>len(a)),None)
                if big is None:
                    break
                u,=set(T[u])&big
            saved=set(nx.shortest_path(T,root,u))
            for b in nx.connected_components(Y.subgraph(a-saved)):
                assert 2*len(b)<=len(a)
            left-=saved
            cnt["centroids"]+=1
    assert 2**(depth-1)*bound<len(X) if depth else len(X)<=bound
    assert all(len(a)<=bound for a in nx.connected_components(X.subgraph(left)))
    cnt["cut budgets"]+=1


def join(rng,cnt):
    # Two actual bivalent-port pieces. Test choosing the nearest connector
    # before choosing the two paths through the requested sites.
    for _ in range(60):
        X=nx.Graph()
        blocks=[]
        for offset in (0,10):
            V=set(range(offset,offset+6))
            A={offset,offset+1}
            B=V-A
            X.add_edges_from(combinations(B,2))
            for u in sorted(A):
                X.add_edges_from((u,v) for v in rng.sample(sorted(B),2))
            blocks.append((V,A,B))
        for a,b in product(blocks[0][1],blocks[1][1]):
            price=rng.randint(1,6)
            nx.add_path(X,[a]+[(a,b,i) for i in range(price-1)]+[b])
        for u,v in product(blocks[0][2],blocks[1][2]):
            (S,A,_),(T,B,_)=blocks
            p=min((nx.shortest_path(X,x,y) for x,y in product(S,T)),key=len)
            assert p[0] in A and p[-1] in B and not set(p[1:-1])&(S|T)
            def menus(G,u,x):
                return {len(w)-1:w for w in nx.all_simple_paths(G,u,x)}
            r=menus(X.subgraph(S),u,p[0])
            s=menus(X.subgraph(T),p[-1],v)
            for i,j in product(r,s):
                path=r[i][:-1]+p+s[j][1:]
                assert nx.is_simple_path(X,path) and len(path)==len(p)+i+j
                cnt["actual joins"]+=1


def charges(rng,cnt):
    # Small full binary occurrence example. Root prices chosen large
    # enough to support all translated child prices. No comparison implied.
    for _ in range(200):
        tree=nx.balanced_tree(2,7)
        prices={}
        mass={}
        bits={}
        for u in reversed(list(tree)):
            children=[v for v in tree[u] if v>u]
            if not children:
                prices[u]=rng.randint(5,50)
                mass[u]=rng.randint(1,30)
                bits[u]=1
            else:
                prices[u]=max(prices[v] for v in children)+2
                mass[u]=sum(mass[v] for v in children)+rng.randint(0,3)
                bits[u]=1+sum(bits[v] for v in children)
            cnt['weighted nodes']+=1
        assert mass[0]<=30*bits[0]
        for leaf in range(127,255):
            ray=nx.shortest_path(tree,0,leaf)
            upper=sum(prices[i] for i in ray[:-1])
            chosen=sum(prices[3+4*i-j] for i,j in zip(ray,ray[1:]))
            assert upper>=chosen
            cnt['records']+=1


def bootstrap(cnt):
    for H,K in product([10**5,10**7,10**12,10**16],range(4,28)):
        if K**4>H//100:
            continue
        w=K**3
        C=20
        m=(C*H+w-1)//w
        assert m*w>=C*H
        # A separate lower guard is needed, even when K^4/H is tiny.
        if w<8*C:
            cnt["below initial reserve threshold"]+=1
            cnt["oversized reserves"]+=int(m>H//4)
            continue
        middle=H//4-m
        assert middle>0 and middle*(middle-1)//4>K*H
        assert m*(w+1)*C*H//K<=2*C*C*H*H//K
        cnt["storage inequalities"]+=1


if __name__=="__main__":
    rng=Random(6402168)
    cnt=Counter()
    for g in nx.graph_atlas_g():
        if len(g)>=4 and nx.is_connected(g):
            balanced(g,2,cnt)
    for _ in range(60):
        g=nx.gnp_random_graph(40,rng.choice([.07,.2,.6]),seed=rng)
        balanced(g,rng.randint(3,6),cnt)
    join(rng,cnt)
    charges(rng,cnt)
    bootstrap(cnt)
    print(sorted(cnt.items()))
