"""Exact finite wheel comparison for an asserted ordinary two-pole spectrum.

Every rim edge is a unit edge. A spoke is bare or a private two-pole with
zero, one, or two unit terminal joins. The second pole is obtained by
adding a three-edge path between the terminals of the first. An actual
two-pole would make any successful comparison a genuine min-degree-three
graph; none of the input integer menus is asserted to be realizable.
"""
from itertools import combinations
import argparse


def dy(n):
    return n>=4 and n&(n-1)==0


def wheel(n,S,linear=False):
    assert not any(dy(x+3) for x in S)
    if not linear and dy(n):
        return None
    E = {1} | {s+2 for s in S}
    types=[("bare",{1})]+[(f"{name}+{k}",{x+k for x in menu})
                           for name,menu in (("S",S),("E",E)) for k in range(3)]
    # Whenever a whole arm menu contains another available menu, choosing
    # the smaller one preserves every exclusion and all required degrees.
    types=[(name,v) for name,v in types if not any(w<v for _,w in types)]
    full=(1<<len(types))-1
    compat={}
    for d in range(1,n):
        arcs=(d,) if linear else (d,n-d)
        for a,(_,u) in enumerate(types):
            compat[d,a]=sum(1<<b for b,(_,v) in enumerate(types)
                             if all(not dy(x+y+r) for x in u for y in v for r in arcs))
    pairs=list(combinations(range(n),2))
    def search(choices):
        change=True
        while change:
            change=False
            for i,j in pairs:
                d=j-i
                for src,dst in ((i,j),(j,i)):
                    v=choices[src]
                    mask=v
                    while mask:
                        bit=mask & -mask
                        mask-=bit
                        if not compat[d,bit.bit_length()-1] & choices[dst]:
                            v-=bit
                    if not v:
                        return None
                    if choices[src]!=v:
                        choices[src]=v
                        change=True
        open_sites=[i for i in range(n) if choices[i].bit_count()>1]
        if not open_sites:
            return [v.bit_length()-1 for v in choices]
        i=min(open_sites,key=lambda j: choices[j].bit_count())
        mask=choices[i]
        while mask:
            bit=mask & -mask
            mask-=bit
            attempt=choices.copy()
            attempt[i]=bit
            solution=search(attempt)
            if solution is not None:
                return solution
    solution=search([full]*n)
    if solution is not None:
        for i,j in pairs:
            assert all(not dy(x+y+r) for x in types[solution[i]][1]
                       for y in types[solution[j]][1] for r in ((j-i,) if linear else (j-i,n-j+i)))
        return [types[s][0] for s in solution]


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--max-rim',type=int,default=56)
    p.add_argument('--menu',nargs='+',type=int,default=[4,7,8,9,10,14])
    args=p.parse_args()
    for n in range(3,args.max_rim+1):
        sol=wheel(n,set(args.menu))
        if sol is not None:
            print('COMPARISON',n,sol)
            break
    else:
        print('No wheel comparison at rim orders 3 through',args.max_rim,'for',sorted(args.menu))
    for n in range(2,args.max_rim+1):
        if wheel(n,set(args.menu),linear=True) is None:
            print('No linear sequence of',n,'spokes; this excludes every longer wheel.')
            break
