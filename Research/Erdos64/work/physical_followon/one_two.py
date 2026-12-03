"""Exact bit-parallel census of dyadic-free {1,2} cut subdivisions."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import graph6,cycles_paths


@cache
def colors(n):
    # Bit j records color vector 2*j; branch 0 fixes the complement ambiguity.
    count=1<<(n-1)
    full=(1<<count)-1
    columns=[0]+[full//((1<<(1<<(i-1)))+1)<<(1<<(i-1)) for i in range(1,n)]
    return full,columns


def solve(n,E):
    full,X=colors(n)
    cuts=[X[u]^X[v] for u,v in E]
    live=full
    for C in sorted(cycles_paths(n,E),key=int.bit_count):
        s=C.bit_count()
        forbidden=[2*s-(1<<k) for k in range(2,(2*s).bit_length()) if 0<=2*s-(1<<k)<=s]
        if not forbidden:continue
        planes=[]
        while C:
            b=C & -C
            carry=cuts[b.bit_length()-1]&live
            C-=b
            for j in range(len(planes)):
                carry,planes[j]=carry&planes[j],carry^planes[j]
            planes.append(carry)
            if not planes[-1]:planes.pop()
        for h in forbidden:
            if h>=1<<len(planes):continue
            eq=live
            for j,P in enumerate(planes):eq &= P if h>>j&1 else ~P
            live ^= eq
        if not live:break
    while live:
        b=live&-live;live-=b
        yield 2*(b.bit_length()-1)


def main():
    out={}
    for n in range(4,int(sys.argv[1])+1,2):
        catalog=(HERE.parent/'reviewer'/f'cub{n:02d}.g6').read_text().splitlines()
        hist=Counter(); survivors=[]
        for g in catalog:
            _,E=graph6(g)
            for c in solve(n,E):
                hist['raw']+=1
                inside=[sum((c>>i&1)==s and (c>>j&1)==s for i,j in E) for s in (0,1)]
                if all(x%2==0 for x in inside) and sum(inside)<len(E):
                    hist['pairable_parity']+=1
                    survivors.append([g,c])
        out[n]=dict(cores=len(catalog),colorings=len(catalog)*(1<<(n-1)),counts=hist,survivors=survivors)
        print(n,len(catalog),dict(hist),flush=True)
        (HERE/'one_two.json').write_text(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':main()
