"""Check module isomorphisms, quotient girth, and 39 literal G78 cycles."""
import json
from pathlib import Path
from itertools import permutations,product
from collections import Counter
from pole_covers import graph6,LIB,bits,wiring
from rung_paths import findcycle
DIR=Path(__file__).parent


def iso(a,b):
    n=len(a);order=sorted(range(n),key=lambda u:(len(a[u]),u));f={};used=set()
    def visit(i):
        if i==n:return True
        u=order[i]
        for v in range(n):
            if v in used or len(a[u])!=len(b[v]):continue
            if any((x in a[u])!=(y in b[v]) for x,y in f.items()):continue
            f[u]=v;used.add(v)
            if visit(i+1):return True
            del f[u];used.remove(v)
        return False
    return len(b)==n and visit(0)


def verify(name,src):
    g=[set(bits(w)) for w in graph6((DIR/src).read_text().strip())]
    data=json.loads((DIR/(name+'_network.json')).read_text());P=data['parts']
    assert sorted(v for S in P for v in S)==list(range(len(g)))
    q=data['quotient'];where={v:k for k,S in enumerate(P) for v in S}
    counts=Counter()
    for k,S in enumerate(P):
        vertices=[{S.index(u) for u in g[v] if u in S} for v in S]
        external=[where[u] for v in S for u in g[v] if u not in S]
        assert sorted(external)==sorted(q[k]) and len(set(q[k]))==len(q[k])==3
        typ=next(t for t in ('A7','B7','H15') if iso(vertices,[set(bits(w)) for w in graph6(LIB[t])]))
        counts[typ]+=1
    print(name,counts)
    if name!='G78':return
    assert counts=={'A7':9,'H15':1}
    qm=[sum(1<<w for w in row) for row in q];assert all(findcycle(qm,L) is None for L in (3,4)) and findcycle(qm,5)
    edges=[(u,v) for u,row in enumerate(g) for v in sorted(row) if u<v];index={e:i for i,e in enumerate(edges)}
    basis={}
    for path in data['cycles']:
        assert len(set(path))==len(path)==32
        row=0
        for a,b in zip(path,path[1:]+path[:1]):row^=1<<index[min(a,b),max(a,b)]
        old=len(basis)
        while row:
            i=(row&-row).bit_length()-1
            if i not in basis:basis[i]=row;break
            row^=basis[i]
        assert len(basis)==old+1
    assert len(basis)==len(edges)-len(g)==39
    print('39 independent even cycles, each simple and length 32')
    # Every local clean S3 assignment on A7 has at least one odd triangle
    # on which its sign is even. In particular its sign cannot be parity.
    g=graph6(LIB['A7']);tree,ch=wiring(g);perms=list(permutations(range(3)))
    tri=[(a,b,c) for a,row in enumerate(g) for b in bits(row) if b>a for c in bits(row&g[b]) if c>b];assert len(tri)==2
    clean=0
    for word in product(perms,repeat=len(ch)):
        h=[0]*21;odd={}
        for (a,b),p in zip(tree+ch,[perms[0]]*len(tree)+list(word)):
            odd[a,b]=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
            for s,t in enumerate(p):
                x,y=3*a+s,3*b+t;h[x]|=1<<y;h[y]|=1<<x
        if any(findcycle(h,L) for L in (4,8,16)):continue
        clean+=1
        assert any((odd[a,b]+odd[b,c]+odd[a,c])%2==0 for a,b,c in tri)
        if not any(odd.values()):assert list(word)==[perms[0]]*len(ch)
    assert clean==10
    print('all 216 grounded local threefold A7 covers checked, 10 clean')


if __name__=='__main__':
    assert __debug__
    verify('G78','exoo_g78_correct.g6');verify('G450','g450_fixed.g6')
