"""Read the Heawood voltage proof DAG over integers, without using the HNF solver.

Every accepted implication is re-evaluated as a literal integer linear
combination in Z^8. Every collision is extracted from the actual base walk.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import lcm
from pathlib import Path
import json


HERE=Path(__file__).resolve().parent
Z=(0,)*8
STATS=Counter()


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))


def neg(x):
    return tuple(-v for v in x)


@lru_cache(maxsize=None)
def coordinates(basis,target):
    """Coordinates and residual in a rational row-echelon decomposition."""
    rem=list(map(Fraction,target)); coefficients=[];last=-1
    for v in basis:
        j=next(i for i,c in enumerate(v) if c)
        assert len(v)==8 and last<j
        last=j
        value=rem[j]/v[j]
        coefficients.append(value)
        if value:
            rem=[a-value*b for a,b in zip(rem,v)]
    return tuple(coefficients),tuple(rem)


def witness(basis,target,extra=Z):
    """Find integers a,k with sum a_i*basis[i] + k*extra = target."""
    co,rt=coordinates(basis,target)
    ce,re=coordinates(basis,extra)
    j=next((j for j,a in enumerate(re) if a),None)
    if j is None:
        if any(rt):return None
        period=lcm(*(v.denominator for v in ce))
        candidates=range(period)
    else:
        fixed=rt[j]/re[j]
        if fixed.denominator!=1 or any(v!=fixed*w for v,w in zip(rt,re)):
            return None
        candidates=[int(fixed)]
    for k in candidates:
        a=[x-k*y for x,y in zip(co,ce)]
        if all(v.denominator==1 for v in a):
            coeff=tuple(map(int,a))
            assert target==tuple(k*extra[j]+sum(u*v[j] for u,v in zip(coeff,basis)) for j in range(8))
            STATS['verified_integer_identities']+=1
            return coeff+(k,)
    return None


def read(name):
    return json.loads((HERE/name).read_text())


def main():
    geo=read('heawood_rectangles.json');dag=read('abelian_proof_dag.json'); refinement=read('abelian_refinement.json')
    edges={(p,n+7) for p in range(1,8) for n in range(1,8) if (p&n).bit_count()%2==0}
    chords=list(map(tuple,geo['chords']));tree=edges-set(chords)
    assert len(chords)==len(set(chords))==8 and len(tree)==13
    seen={1}
    for _ in range(14):
        for u,v in tree:
            if u in seen or v in seen:seen.update((u,v))
    assert len(seen)==14

    def examine(ring):
        assert len(ring)>=4
        pref=[Z]
        for i,a in enumerate(ring):
            b=ring[(i+1)%len(ring)]
            assert b!=ring[(i-1)%len(ring)]
            edge=tuple(sorted((a,b)));assert edge in edges
            v=list(pref[-1])
            if edge in chords:
                v[chords.index(edge)]+=1 if a<b else -1
            pref.append(tuple(v))
        gaps=[minus(pref[j],pref[i]) for i,j in combinations(range(len(ring)),2) if ring[i]==ring[j]]
        return pref[-1],gaps

    cycles=geo['cycles']; volt=[]; eights=[]
    for ci,c in enumerate(cycles):
        v,g=examine(c)
        assert not g and v==tuple(geo['vectors'][ci])
        volt.append(v)
        if len(c)==8:eights.append(v)
    assert len(eights)==21
    def at(c,x):
        i=c.index(x)
        return c[i:]+c[:i]+[x]

    valid_pairs=set()
    for i,j,p in geo['configurations']:
        a,b=cycles[i],cycles[j]
        assert len(a)==len(b)==6 and set(a).isdisjoint(b)
        assert len(p)==len(set(p))==3 and p[0] in a and p[-1] in b and p[1] not in a+b
        aa=at(a,p[0]);bb=at(b,p[-1]);word=aa.copy()
        for step in (p,bb,p[::-1],aa[::-1],p,bb[::-1],p[::-1]):
            assert word[-1]==step[0]
            word.extend(step[1:])
        assert word[0]==word[-1] and len(word)==33
        word.pop()
        assert max(Counter(word).values())==4
        total,gaps=examine(word)
        x,y=volt[i],volt[j]
        options={x,y,minus(x,y),minus(x,neg(y))}
        assert total==Z and Z not in options and set(gaps)<=(options|{neg(w) for w in options})
        valid_pairs.add((i,j))
        STATS['literal_rectangles']+=1
    STATS['cycle_pairs']=len(valid_pairs)

    def immutable(rows):
        return tuple(map(tuple,rows))
    refinements={immutable(p['basis']):p['walk'] for p in refinement['proofs']}
    nodes=dag['nodes'];bases=[immutable(n['basis']) for n in nodes]
    seen=set();visiting=set();used_refinements=set()
    def verify(i):
        if i in seen:return
        assert 0<=i<len(nodes) and i not in visiting
        visiting.add(i)
        n=nodes[i];B=bases[i]
        if 'zero_eight' in n:
            assert witness(B,eights[n['zero_eight']]) is not None
            STATS['base_cycle_leaves']+=1
        elif 'pair' in n:
            f,g=n['pair'];assert (f,g) in valid_pairs
            a,b=volt[f],volt[g]
            assert len(n['children'])==4
            for child,eq in zip(n['children'],(a,b,minus(a,b),minus(a,neg(b)))):
                assert 0<=child<len(nodes)
                for row in bases[child]:
                    assert witness(B,row,eq) is not None
                verify(child)
                STATS['branch_implications']+=1
            STATS['four_way_splits']+=1
        else:
            assert n['refine'] is True and B in refinements
            ring=refinements[B]
            assert len(ring)==16 and max(Counter(ring).values())<=2
            total,gaps=examine(ring)
            assert witness(B,total) is not None
            # Ignore all supplied collision bases; check every literal pair.
            for gap in gaps:
                assert any(witness(B,c,gap) is not None for c in eights)
            STATS['literal_gap_implications']+=len(gaps)
            STATS['literal_refinement_walks']+=1
            used_refinements.add(B)
        visiting.remove(i);seen.add(i)
    assert bases[dag['root']]==()
    verify(dag['root'])
    assert len(seen)==len(nodes) and used_refinements==set(refinements)
    STATS['reachable_nodes']=len(seen)
    print(json.dumps(STATS,indent=1),flush=True)
    (HERE/'verify_abelian_heawood.json').write_text(json.dumps(STATS,indent=1)+'\n')


if __name__=='__main__':
    main()
