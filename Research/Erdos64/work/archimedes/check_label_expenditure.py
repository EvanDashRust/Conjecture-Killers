"""Finite checks of the incidence decomposition, transition windows and frozen center charges."""
from collections import Counter
from itertools import combinations, pairwise
from random import Random
import networkx as nx

rng=Random(648762)
cnt=Counter()


def check(g,rows):
    verts=next(iter(g))
    k=set().union(*rows.values())
    blocks=list(nx.biconnected_components(g))
    tree=nx.Graph()
    tree.add_nodes_from(g)
    for i,b in enumerate(blocks):
        tree.add_edges_from((-i-1,v) for v in b)
    root=rng.choice(list(g))
    tree=nx.bfs_tree(tree,root)
    desc={}
    score={}
    for v in reversed(list(tree)):
        desc[v]=set().union(*(desc[c] for c in tree[v]))
        if v>=0:
            desc[v].add(v)
        score[v]=sum(len(rows[w]) for w in desc[v])
    heavy={v for v in tree if v>=0 and score[v]>=3}
    if not heavy:
        assert len(k)<=2
        return
    leaves=[]
    pieces=[]
    for v in heavy:
        ds=[]
        for b in tree[v]:
            h=heavy&set(tree[b])
            light=set(tree[b])-h
            part=set().union(*(desc[c] for c in light))
            gate=h|{v}
            assert all(score[c]<=2 for c in light)
            assert all(set(g[z])<=gate|part for z in part)
            pieces.append(part)
            if h:
                ds.extend(h)
                cnt["connector gates"]+=len(gate)
            else:
                cnt["side blocks"]+=1
        if not ds:
            leaves.append(v)
    # Descendant masses are disjoint when the chosen centers are sites.
    for u,v in combinations(leaves,2):
        assert not desc[u]&desc[v]
    assert set().union(*pieces,heavy)==set(g)
    assert len(heavy)+sum(map(len,pieces))==len(g)
    for v in leaves:
        assert all(set(g[w])<=desc[v] for w in desc[v]-{v})
    cnt["disjoint leaf tests"]+=len(leaves)
    cnt["components"]+=1


def transitions():
    for _ in range(1400):
        pieces=[set(rng.choices(range(12),k=rng.randrange(5)))
                for j in range(rng.randint(4,25))]
        units=[]
        for i,v in enumerate(pieces):
            if not v:
                continue
            if len(v)==1 and units and v==units[-1][0]:
                units[-1][2]=i
            else:
                units.append([v,i,i])
        m=len(units)
        g=nx.Graph()
        for i in range(1,m):
            a,l,r=units[i-1]
            b,s,t=units[i]
            assert a|b==set().union(*pieces[l:t+1])
            assert len(a|b)>=2
            g.add_edges_from(combinations(a|b,2))
        if m>=2:
            assert nx.is_connected(g) and set(g)==set().union(*pieces)
            cnt["connected price trees"]+=1
        if m>=3:
            e=m-1
            if len(units[0][0]|units[e][0])==1:
                e-=1
                cnt["repeated outer name"]+=1
            assert len(units[0][0]|units[e][0])>=2
            assert len(set().union(*pieces))<=4*(units[e][1]-units[0][2]+1)+4
            cnt["bracketed runs"]+=1


def offers():
    # Repeated frozen edges are allowed in the projected even multigraph.
    for _ in range(1100):
        d=rng.randint(2,18)
        g=nx.MultiGraph()
        for i in range(d):
            g.add_edge(i,i+1,weight=-1)
        for _ in range(rng.randint(1,6)):
            u,v=rng.sample(range(d+1),2)
            g.add_edge(u,v,weight=rng.randint(1,3))
        base=nx.Graph()
        base.add_nodes_from(g)
        edges=list(g.edges(keys=True,data="weight"))
        # Generate an even set uniformly by chords of the exterior path.
        path={}
        variants=[]
        for j,(u,v,k,w) in enumerate(edges):
            if w<0:
                path[min(u,v)]=j
        variants=[{j}|{path[x] for x in range(min(a,b),max(a,b))}
                  for j,(a,b,k,w) in enumerate(edges) if w>0]
        counts=Counter()
        for mask in range(1<<len(variants)):
            got=set()
            for i,s in enumerate(variants):
                if mask & (1<<i):
                    got ^= s
            counts.update(got)
        for i,n in counts.items():
            assert n==1<<(len(variants)-1)
        assert all(j in counts for j,(_,_,_,w) in enumerate(edges) if w>0)
        cnt["cyclic averaging"]+=1


if __name__=='__main__':
    for _ in range(900):
        n=rng.randint(5,40)
        g=nx.random_labeled_tree(n,seed=rng)
        for _ in range(rng.randint(0,6)):
            g.add_edge(*rng.sample(range(n),2))
        r=rng.randint(2,14)
        rows={v:set(rng.choices(range(r),k=rng.choice([0,0,1,1,2,3]))) for v in g}
        check(g,rows)
    transitions()
    offers()
    for k in sorted(cnt):
        print(k,cnt[k])
