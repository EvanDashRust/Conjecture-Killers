"""Exact center routes between two expanded end stages at small total charge."""
from itertools import product
from critical_stage_controls import positive_cells, extend, spectrum, has_cycle


def centers():
    rung=((2,1),(0,1),(0,1))
    spectra=set()
    for special in [None]+positive_cells():
        for a,b in ([(0,0)] if special is None else product(range(2),repeat=2)):
            chain=[rung] if special is None else [rung]*a+[special]+[rung]*b
            g,l,r=chain[0]
            for cell in chain[1:]:
                g,r=extend(g,r,cell)
            if any(has_cycle(g,k) for k in (4,8,16) if k<=len(g)):
                continue
            routes=tuple(tuple(spectrum(g,u,v)) for u in l for v in r)
            spectra.add((0 if special is None else 2,routes))
    return spectra


def run(gaps):
    surviving=set()
    for charge, routes in centers():
        for x,y in product(range(-3,4), repeat=2):
            aa=(max(0,-x),max(0,x)); bb=(max(0,-y),max(0,y))
            d=min(aa[i]+bb[j]+min(routes[2*i+j]) for i,j in product(range(2),repeat=2))
            for s in product(range(2,5),repeat=4):
                if sum(s)+charge>10:
                    continue
                lengths={2*(aa[i]+bb[j])-2+s[i]+s[2+j]+c
                         for i,j in product(range(2),repeat=2) for c in routes[2*i+j]}
                B=max(lengths)
                if B==2*d+4 and all(B-t not in lengths for t in gaps):
                    surviving.add((charge,x,y,s,d,tuple(sorted(B-v for v in lengths))))
    print("forbidden deficits",gaps,"surviving parameter rows",len(surviving))
    for row in sorted(surviving)[:8]:
        print(row)


if __name__=="__main__":
    run((1,2))
    run((1,2,5,6))
