"""Exact lengths of cycles through two prescribed disjoint cap edges."""
from collections import Counter
from itertools import combinations
from math import gcd
import sys
from check_primitive_torso import BASE, sites, unpack
from three_cut_substitution import cycles
from two_monitor_cycle_lattice import three_connected


def run(bound):
    for n in range(4,bound+1,2):
        stats=Counter()
        examples={}
        for data in (BASE / f'cub{n:02}.g6').read_bytes().splitlines():
            g=unpack(data)
            if not three_connected(g):
                continue
            edges=[(i,j) for i in range(n) for j in sites(g[i]) if i<j]
            records=[]
            for c in cycles(g,0):
                mask=frozenset(tuple(sorted(pair)) for pair in zip(c,c[1:]+c[:1]))
                records.append((len(c),mask))
            for e,f in combinations(edges,2):
                if set(e)&set(f) or any(e not in z and f not in z and l&(l-1)==0 for l,z in records):
                    continue
                menu=sorted({l-2 for l,z in records if e in z and f in z})
                d=0
                for l in menu:
                    d=gcd(d,l-menu[0])
                stats[d]+=1
                if d not in (1,2):
                    examples.setdefault(d,(data.decode(),e,f,menu))
        print(n,dict(stats),examples,flush=True)


if __name__=='__main__':
    run(int(sys.argv[1]) if len(sys.argv)>1 else 12)
