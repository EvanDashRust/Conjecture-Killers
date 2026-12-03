"""Test every two-terminal overlay of two small dyadic-free blocks.

Circuits crossing the two-vertex separator use exactly one nontrivial
simple terminal path on each side, apart from a possible shared edge.
We verify all powers independently in the assembled graph for witnesses.
"""
from itertools import combinations,combinations_with_replacement
from parity_search import graph6,bits
from rung_paths import findcycle


def paths(adj,i,j):
    def dfs(v,used,k):
        if v==j:
            yield k
        else:
            for w in bits(adj[v]&~used):
                yield from dfs(w,used|(1<<w),k+1)
    return frozenset(dfs(i,1<<i,0))


def make(a,b,p,q):
    g=a[:]
    mp={q[0]:p[0],q[1]:p[1]}
    for i in range(len(b)):
        if i not in mp:
            mp[i]=len(g)
            g.append(0)
    for i,row in enumerate(b):
        for j in bits(row):
            g[mp[i]] |= 1<<mp[j]
    return g


def power(x):return x>=4 and x&(x-1)==0


def run():
    library={n:graph6(q) for n,q in [('K3','Bw'),('A7','FANTO'),('B7','FCS~?'),('H15','N???GgIcAOEAIA`OGS?')]}
    spectrum={}
    for n,g in library.items():
        for p in combinations(range(len(g)),2):
            spectrum[n,p]=paths(g,*p)
    best=None
    for x,y in combinations_with_replacement(spectrum,2):
        a,p=x;b,q=y
        if any(power(i+j) for i in spectrum[x] for j in spectrum[y]):continue
        g=make(library[a],library[b],p,q)
        assert not any(findcycle(g,1<<k) for k in range(2,len(g).bit_length()))
        waste=3*len(g)-sum(row.bit_count() for row in g)
        if best is None or waste<best[0]:
            best=waste,(x,y),[list(bits(row)) for row in g]
    print(best)


if __name__=='__main__':run()
