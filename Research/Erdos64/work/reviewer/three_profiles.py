"""Compare three-terminal simple path spectra under every terminal permutation."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path

from balanced40 import spectrum
from two_defects import graph6,has_cycle

BASE=Path(__file__).parent
PROBES={'triangle':'Bw','seven_a':'FANTO','seven_b':'FCS~?','fifteen':'N???GgIcAOEAIA`OGS?'}
PAIRS=((0,1),(0,2),(1,2))


def data(token):
    g=graph6(token.encode())
    ports=[v for v,neighbors in enumerate(g) if neighbors.bit_count()==2]
    assert len(ports)==3 and all(a.bit_count() in (2,3) for a in g)
    return g,[frozenset(spectrum(g,ports[i],ports[j])) for i,j in PAIRS]


def includes(big,small):
    for p in permutations(range(3)):
        if all(small[k]<=big[PAIRS.index(tuple(sorted((p[i],p[j]))))] for k,(i,j) in enumerate(PAIRS)):
            return p
    return None


def main():
    items={name:data(q) for name,q in PROBES.items()}
    for k,(g,s) in items.items():
        assert all(not has_cycle(g,1<<p) for p in range(2,len(g).bit_length()))
        print(k,[sorted(t) for t in s])
    for n in [7,15,17,19,21]:
        counts=Counter();free=Counter()
        for q in (BASE/f'three_poles_{n}.g6').read_text().splitlines():
            g,s=data(q)
            passing=tuple(k for k,(small,S) in items.items() if len(small)<n and includes(s,S) is not None)
            counts[passing]+=1
            if not has_cycle(g,16):free[passing]+=1
        print(n,'all square-/octagon-free',dict(counts),'dyadic-free',dict(free))
    for s in range(1,9):
        for h in range(s+1):
            assert any(4*s+2*h<=1<<k<=7*s+8*h for k in range(2,12))
    print('all 44 short-quotient-cycle cases certified')


if __name__=='__main__':main()
