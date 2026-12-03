"""Reconstruct and verify a cubic square- and octagon-free obstruction to a balanced dyadic K4."""
from collections import deque
from pathlib import Path

from two_defects import has_cycle

BLOCK = [(1,0),(2,0),(2,1),(3,1),(4,2),(5,3),(6,3),(6,5),(7,4),(8,4),
         (9,5),(10,6),(11,7),(12,7),(12,11),(13,8),(13,12),(14,8),(14,13),
         (15,9),(15,10),(16,9),(17,10),(17,11),(17,15),(18,14),(18,16),(19,16),(19,18)]


def masks(n, edges):
    g=[0]*n
    for a,b in edges:
        assert a!=b and not g[a]>>b&1
        g[a]|=1<<b
        g[b]|=1<<a
    return g


def pack(g):
    n=len(g)
    bits=[(g[b]>>a)&1 for b in range(n) for a in range(b)]
    bits.extend([0]*((-len(bits))%6))
    return chr(n+63)+''.join(chr(63+sum(z<<(5-i) for i,z in enumerate(bits[j:j+6]))) for j in range(0,len(bits),6))


def spectrum(g, start, target):
    lengths=set()
    def visit(u, used, depth):
        if u==target:
            lengths.add(depth)
            return
        options=g[u]&~used
        while options:
            b=options&-options
            options^=b
            visit(b.bit_length()-1, used|b, depth+1)
    visit(start,1<<start,0)
    return sorted(lengths)


if __name__=='__main__':
    q=masks(20,BLOCK)
    assert [i for i,v in enumerate(q) if v.bit_count()==2] == [0,19]
    assert all(x.bit_count() in (2,3) for x in q)
    assert not has_cycle(q,4) and not has_cycle(q,8) and has_cycle(q,16)
    lengths=spectrum(q,0,19)
    assert min(lengths)==6
    print('block p-q path lengths',lengths)
    edges=BLOCK+[(a+20,b+20) for a,b in BLOCK]+[(19,20),(39,0)]
    g=masks(40,edges)
    assert all(v.bit_count()==3 for v in g)
    assert not has_cycle(g,4) and not has_cycle(g,8) and has_cycle(g,16)
    root=Path(__file__).parent
    (root/'balanced40.g6').write_text(pack(g)+'\n')
    (root/'balanced_block20.g6').write_text(pack(q)+'\n')
    print('40 vertices, 60 edges; p=2,4 forbidden by the missing cycles; p=8 forbidden by the cut; p>=16 requires 46 vertices')
