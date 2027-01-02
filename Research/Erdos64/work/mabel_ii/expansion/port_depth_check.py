"""Deterministic tests for repeated-port DFS and the physical bags."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from itertools import combinations
import networkx as nx

C=Counter()
rng=Random(642028)


def test(ports,edges,ordered=True):
    # Edges specify the actual port vertices (cell,position) at both ends.
    n=len(ports)
    leaves=[[] for _ in ports]
    for x,y in edges:
        assert x[0]!=y[0]
        leaves[x[0]].append((x,y))
        leaves[y[0]].append((y,x))
    parent={}
    travel={}
    paths={}
    tree=nx.Graph()
    tree.add_nodes_from(range(n))
    def visit(x,path):
        paths[x]=path+[x]
        scan=leaves[x]
        if ordered and x in travel:
            scan=sorted(scan,key=lambda e:e[0]==travel[x][1])
        for a,b in scan:
            t=b[0]
            if t not in paths:
                parent[t]=x
                travel[t]=(a,b)
                tree.add_edge(t,x)
                visit(t,paths[x])
    roots=[]
    for x in range(n):
        if x not in paths:
            roots.append(x)
            visit(x,[])
    tree.add_edges_from(zip(roots,roots[1:]))
    assert nx.is_tree(tree)
    def below(u,v):
        return u in paths[v]
    bags=[]
    R=max(ports)
    violations=0
    for v in range(n):
        bag={(v,i) for i in range(ports[v])}
        pay=0
        bound=R
        far=None
        for j,u in enumerate(paths[v][:-1]):
            active={a for a,b in leaves[u] if below(v,b[0])}
            bag.update(active)
            if not active:
                continue
            if far is None:
                far=u
                bound+=R
                continue
            child=paths[v][j+1]
            same=travel[u][1]==travel[child][0]
            if same:
                C['same-port ancestor tests']+=1
                if active!={travel[u][1]}:
                    violations+=1
                pay+=1
            else:
                pay+=ports[u]
        bags.append(bag)
        if ordered:
            assert len(bag)<=bound+pay and violations==0
        if far is not None and parent[v]!=far:
            # Choose the back edge and measure that single fundamental circuit.
            e=next((a,b) for a,b in leaves[far] if below(v,b[0]))
            bottom=e[1][0]
            chain=paths[bottom][paths[bottom].index(far):]
            circuit=[travel[x] for x in chain[1:]]+[(e[1],e[0])]
            bill=0
            for i,(x,y) in enumerate(circuit):
                before=circuit[i-1][1]
                assert x[0]==before[0]
                bill+=1 if x==before else ports[x[0]]
            assert pay<=bill
            C['single-circuit bills']+=1
    assert all(any(x in bag and y in bag for bag in bags) for x,y in edges)
    for v,p in enumerate(ports):
        for i in range(p):
            loc=[j for j,bag in enumerate(bags) if (v,i) in bag]
            assert loc and nx.is_connected(tree.subgraph(loc))
            C['connected port occurrences']+=1
    # Whole-cell weight placement. Add all internal clique edges only to
    # make the connectivity after deletion harder.
    masses=[rng.randint(1,20) for _ in ports]
    total=sum(masses)
    centroids=[]
    for v in range(n):
        if all(2*sum(masses[t] for t in part)<=total
               for part in nx.connected_components(tree.subgraph(set(range(n))-{v}))):
            centroids.append(v)
    assert centroids
    cut=bags[centroids[0]]
    U=nx.Graph()
    U.add_nodes_from(range(n))
    U.add_edges_from((x[0],y[0]) for x,y in edges if x not in cut and y not in cut)
    for comp in nx.connected_components(U):
        assert len(comp)==1 or 2*sum(masses[t] for t in comp)<=total
    C['centroid tests']+=1
    return violations


def graphs():
    for n in range(2,21):
        for _ in range(32):
            ports=[rng.randrange(1,7) for _ in range(n)]
            edges=[]
            for u,v in combinations(range(n),2):
                if rng.random()<min(0.8,3/n):
                    for j in range(rng.choice([1,1,2,4])):
                        edges.append(((u,rng.randrange(ports[u])),(v,rng.randrange(ports[v]))))
            edges=list(dict.fromkeys(edges))
            rng.shuffle(edges)
            test(ports,edges)
    for n in range(4,23):
        ports=[3]*n
        chain=[((i,0),(i+1,0)) for i in range(n-1)]
        chords=[((i,j),(n-1,j)) for i in range(n-2) for j in (1,2)]
        assert test(ports,chain+chords,False)>0
        test(ports,chain+chords,True)
        C['wrong-order failures']+=1


def bands():
    for p in range(2,17):
        for mask in range(1,1<<(p-1)):
            menu=[x+1 for x in range(p-1) if mask>>x&1]+[p]
            c=F(len(menu)-1,p)
            g=max(y-x for x,y in zip(menu,menu[1:]))
            assert g<=(1-c)*p and (1-c)*(1+c/2)<1
            C['menu band tests']+=1
    for _ in range(1500):
        q=rng.randint(2,1000)
        p=rng.randint(10,10**6)
        A=F(q-1,q)
        assert A*(1+F(1,2*q))<1
        assert max(0,p-2*(p//3))>=F(p,3)
        C['slope and threshold inequalities']+=1


if __name__=='__main__':
    graphs()
    bands()
    for k in sorted(C):
        print(k,C[k])
