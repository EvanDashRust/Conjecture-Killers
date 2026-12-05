"""Physical cycle-space and local phase audits for periodic monotone rim chains."""

from collections import Counter
from itertools import product


def graph(n, x, y, rail):
    length = 3 * (x + y) + 2 * rail
    short_row = tuple(j*x for j in range(4))
    long_row = tuple(length-rail-j*y for j in range(4))
    edges = [(length*r+i, length*r+(i+1) % length)
             for r in range(n) for i in range(length)]
    for r in range(n-1):
        for a,b in zip(long_row, short_row):
            edges.append((length*r+a, length*(r+1)+b))
    return edges


def cycle_basis(edges):
    order = max(max(edge) for edge in edges) + 1
    neighbors = [[] for _ in range(order)]
    for i,(u,v) in enumerate(edges):
        assert u != v and not any(w==v for w,_ in neighbors[u])
        neighbors[u].append((v,i))
        neighbors[v].append((u,i))
    parent = {0:0}
    root_paths = {0:0}
    tree_edges = set()
    queue = [0]
    while queue:
        u=queue.pop()
        for v,i in neighbors[u]:
            if v not in parent:
                parent[v]=u
                root_paths[v]=root_paths[u] ^ (1 << i)
                tree_edges.add(i)
                queue.append(v)
    assert len(parent)==order
    cycles=[root_paths[u]^root_paths[v]^(1<<i)
            for i,(u,v) in enumerate(edges) if i not in tree_edges]
    return cycles,neighbors


def check_window(x, y, rail):
    edges=graph(4, x, y, rail)
    basis,neighbors=cycle_basis(edges)
    assert len(basis)==13
    counts=Counter(len(ns) for ns in neighbors)
    even=[0]
    for cycle in basis:
        even.extend(z^cycle for z in even[:])
    assert len(even)==len(set(even))==8192
    simple=Counter()
    for mask in even[1:]:
        # Maximum degree three guarantees every nonempty even component is a
        # simple cycle. Count the first actual component by physical edges.
        i=(mask & -mask).bit_length()-1
        start,u=edges[i]
        last=start
        count=1
        while u!=start:
            choices=[v for v,j in neighbors[u] if v!=last and mask & (1 << j)]
            assert len(choices)==1
            last,u=u,choices[0]
            count+=1
        if count==mask.bit_count():
            simple[count]+=1
    assert not any(n & (n-1)==0 for n in simple)
    print('vertices',len(neighbors),'edges',len(edges),'degree counts',dict(sorted(counts.items())))
    print('cycle-space dimension',len(basis),'simple cycles',sum(simple.values()),
          'minimum',min(simple),'maximum',max(simple))
    print('physical residues mod 32',sorted({n%32 for n in simple}))
    print('physical dyadic lengths',sorted(n for n in simple if n & (n-1)==0))


def stable_dyadic_residues(g):
    terms=[]
    u=4%g
    while u not in terms:
        terms.append(u)
        u=(2*u)%g
    return set(terms[terms.index(u):])


def cap_residues(g, x):
    # Quotient by two in the even subgroup of Z/g.
    m=g//2
    s={sum(x[i:j]) for i in range(3) for j in range(i+1,4)}
    alternate=x[0]+x[2]
    left={0,2+alternate}|{1+t for t in s}
    right={0,2-alternate}|{1-t for t in s}
    return {2*((a+b-1)%m) for a in left for b in right}


def main():
    for g in (4,8,12):
        target=stable_dyadic_residues(g)
        cases=0
        for x in product(range(g//2), repeat=3):
            assert target & cap_residues(g,x), (g,x)
            cases+=1
        print('g',g,'tested',cases,'triples against stable dyadic residues',sorted(target))
    for g, x in ((16,3),(32,4)):
        actual=cap_residues(g,(x,x,x))
        assert actual.isdisjoint(stable_dyadic_residues(g))
        print('g',g,'end-cap residues',sorted(actual))
        check_window(x,g-x,(g-2)//2)


if __name__=='__main__':
    main()
