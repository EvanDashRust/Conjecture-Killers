"""Direct checks of donor pairing and lead budgets.
The imported graph primitives and two-vertex deletions are in the batch check.
"""
from collections import Counter
from itertools import product, combinations
from math import comb
from check_batch_retargeting import edge, node, erase, copy, robust, skeleton, cycles, paths


def example(physical):
    g,r,records,mark=skeleton(5,2,long=physical)
    w=[]
    for v,_,_ in records:
        g[v].remove(2);g[2].remove(v)
        x=node(g);w.append(x)
        edge(g,x,v);edge(g,x,2)
    edge(g,*w)
    S=set().union(*(U|{v} for v,ends,U in records))
    original=copy(g)
    donors=[]
    for v,ends,U in records:
        F=erase(g,set(g)-U-{v})
        r0=max(g)+1;F[r0]=set()
        for rho in ends:edge(F,rho,r0)
        donors.append((F,v,r0,set(paths(F,v,r0))))
    R=erase(g,S)
    assert all(len(R[t])==2 for t in w)
    return R,donors,w,original,r+2,mark


def assign(R,donors,pairs,leads):
    g=copy(R);base=max(g)+1
    for (F,v,r0,menu),(a,b),(k,j) in zip(donors,pairs,leads):
        identify={}
        for term,u,delta in ((v,a,k),(r0,b,j)):
            if delta:
                identify[term]=base;g[base]=set();edge(g,u,base);base+=1
            else:identify[term]=u
        for x in F:
            if x not in identify:
                g[base]=set();identify[x]=base;base+=1
        for x,adj in F.items():
            for y in adj:
                if y>x:edge(g,identify[x],identify[y])
    return g


def expected_lengths(R,donors,pairs,leads):
    g=copy(R)
    extra={}
    lengths=set()
    for (F,v,r0,menu),(a,b),s in zip(donors,pairs,leads):
        heights={len(p) for p in cycles(F)}
        assert all(L&(L-1) for L in heights)
        lengths.update(heights)
        u=max(g)+1;g[u]=set()
        edge(g,a,u);edge(g,b,u)
        extra[u]={c+sum(s) for c in menu}
    for circuit in cycles(g):
        choices=[extra[y] for y in circuit if y in extra]
        for terms in product(*choices):
            lengths.add(len(circuit)-2*len(choices)+sum(terms))
    return lengths


def check(physical):
    R,D,w,G,r,mark=example(physical)
    if not physical:
        priori=robust(G)
        assert priori[r]==1
    totals=Counter()
    pairs=list(combinations(w+[0,1,mark[0]],2))
    for a,b in product(pairs,repeat=2):
        if not set(w)<=set(a+b):continue
        for bits in product((0,1),repeat=4):
            if sum(bits)>2:continue
            leads=[bits[:2],bits[2:]]
            g=assign(R,D,[a,b],leads)
            delta=sum(bits)-2
            assert len(g)==len(G)+delta
            assert sum(map(len,g.values()))==sum(map(len,G.values()))+2*delta
            if not physical and not delta:
                after=robust(g)
                assert max(after,default=0)<r
            if physical:
                actual={len(p) for p in cycles(g)}
                assert actual==expected_lengths(R,D,[a,b],leads)
            totals['all']+=1
            totals['same_order']+=not delta
            totals['parallel']+=a==b
            totals['marker_target']+=mark[0] in a+b
    return totals


if __name__=="__main__":
    print('vector at equal order, degree arithmetic at all orders',dict(check(False)))
    print('independent physical cycle pricing',dict(check(True)))
