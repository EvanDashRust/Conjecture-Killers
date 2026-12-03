"""Check the finite ingredients in the four-/five-sheet H7A ring theorem."""
from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter
from pathlib import Path
import json
from pole_covers import graph6,LIB,wiring,bits
from quotient_network import path_list
from cover_seven_census import census


def main():
    root=Path(__file__).parent
    D=json.loads((root/'G78_network.json').read_text())
    ring=[1,2,3,4,5,9]
    assert all(y in D['quotient'][x] and len(D['parts'][x])==7 for x,y in zip(ring,ring[1:]+ring[:1]))
    g=graph6(LIB['A7']);tree,ch=wiring(g);ports=[u for u,s in enumerate(g) if s.bit_count()==2]
    transitive={};tested=0;allfive=set()
    for n in range(1,6):
        res=census(n);P=list(permutations(range(n)));identity=P[0]
        transitive[n]=len(res['clean'])
        if n>1:assert res==json.loads((root/f'seven_cover{n}.json').read_text())
        for word,_ in res['clean']:
            trans={}
            for (x,y),idx in zip(tree+ch,[0]*len(tree)+word):
                p=P[idx];trans[x,y]=p;trans[y,x]=tuple(p.index(i) for i in range(n))
            for a,b in combinations(ports,2):
                paths=path_list(g,set(range(7)),a,b)
                def perm(path):
                    r=identity
                    for x,y in zip(path,path[1:]):r=tuple(trans[x,y][i] for i in r)
                    return r
                def odd(f):return sum(u>v for i,u in enumerate(f) for v in f[i+1:])%2
                unions=[]
                for p in paths:
                    if len(p)!=5:continue
                    for q in paths:
                        if len(q)!=6:continue
                        # Coincident base vertices have identical transports from a.
                        if not all(perm(p[:p.index(x)+1])==perm(q[:q.index(x)+1]) for x in set(p)&set(q)):continue
                        unions.append(perm(p))
                assert unions
                if n in (2,4):
                    assert any(odd(perm(p))!=odd(unions[0]) for p in paths)
                if n in (1,5):
                    # In every clean degree-five component the literal grounded
                    # word has at most one nonidentity edge.  Only use identity
                    # edges.  Their copies occupy disjoint sheets simultaneously.
                    assert sum(p!=identity for p in (trans[x,y] for x,y in tree+ch))<=1
                    S=tuple(sorted({len(p) for p in paths if all(trans[x,y]==identity for x,y in zip(p,p[1:]))}))
                    allfive.add(S)
                tested+=1
    assert transitive=={1:1,2:3,3:0,4:1,5:2}
    for W in combinations_with_replacement(sorted(allfive),6):
        S={0}
        for w in W:S={x+y for x in S for y in w}
        assert 32 in S
        T={0}
        for _ in range(5):T={x+y for x in T for y in S}
        assert 128 in T
    print('clean connected cover types',transitive,'audited port-pair cases',tested)
    print('all five-lap sumsets verified for',sorted(allfive))


if __name__=='__main__':
    assert __debug__
    main()
