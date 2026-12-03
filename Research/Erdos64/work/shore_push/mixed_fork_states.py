"""Inclusion-minimal physical-length requirements at each possible fork depth.

For a fixed root distance window [d,2d], consider arbitrary finite binary
trees.  A surviving state is an arithmetic relaxation, not a realized pole.
"""
import argparse
from functools import cache
from itertools import combinations_with_replacement, product
import json
from unequal_two_levels import bits, lengths, minimal, primitive, serial
from fork_chart_ears import addable_ears, chart, dyadic
from fork_end_test import end_pairs


@cache
def source(a,b):
    delta = b-2*a
    if b<17 or delta<3 or 41*delta<15*a-117:
        return ()
    if delta<=4 and a>=7:
        return tuple(minimal([serial(a,b),*primitive(a,b,True)]))
    x=max(0,(22*a-126-46*delta+30)//31)
    shifts = range(2) if delta<=5 else range(1)
    low = {a+3*i+j for i in range(x+1) for j in shifts}
    high = set(range(b-x-max(shifts),b+1))
    menus = [bits(low|high)]
    if a==2 or b>=3*a-4:
        # Dropping the chart details at larger charge enlarges the model.
        menus.append(bits((a,b)))
    return tuple(minimal(menus))


@cache
def self_witnesses(a,b):
    """Every real leaf fails an identical iteration by the first narrow depth."""
    depth=(b-2*a+1)//2
    powers=[1<<k for k in range(2,(2*b+8*depth+7).bit_length())]
    bad_sums={p-h for p in powers for i in range(depth) for h in range(6*i+5,8*i+7)}
    return tuple(bits((x,y)) for x in range(a,b+1) for y in range(x,b+1) if x+y in bad_sums)


@cache
def sharpened(a,b):
    pairs=self_witnesses(a,b)
    return tuple(minimal(m|pair for m in source(a,b) for pair in pairs))


def scan(d, sharpen=frozenset(), clauses=None):
    # Comparisons with an arbitrary partner may exceed 3 times the smaller
    # menu's maximum.  Use the common bound 4*d+6 in the actual test.
    powers=[1<<k for k in range(2,(4*d+7).bit_length())]
    @cache
    def bad(m):
        return bits(y for x in lengths(m) for p in powers for t in (5,6)
                    if (y:=p-t-x)>=0)
    following={}
    rows=[]
    for h in range((2*d-17)//4,-1,-1):
        lo=max(2,d-3*h)
        hi=2*d-4*h
        options={}
        for a in range(lo,(hi-3)//2+1):
            for b in range(max(17,2*a+3),hi+1):
                cases=sharpened(a,b) if (a,b) in sharpen else source(a,b)
                for extra in (clauses or {}).get((a,b),()):
                    cases=minimal(n for m in cases for n in
                                  ([m] if m&extra else [m | (1<<u) for u in lengths(extra)]))
                for m in cases:
                    options.setdefault(m,dict(leaf=[a,b],required=list(lengths(m))))
        for p,q in combinations_with_replacement(following,2):
            if bad(p)&q:
                continue
            u=p|q
            options.setdefault((u<<3)|(u<<4),[following[p],following[q]])
        surviving=minimal(options)
        following={m:options[m] for m in surviving}
        rows.append((h,len(options),len(following)))
    return dict(d=d,levels=rows,root_choices=len(following),
                example=next(iter(following.values()),None))


def leaves(tree):
    if isinstance(tree,dict):
        yield tree
    else:
        for child in tree:
            yield from leaves(child)


@cache
def geometry(a,b,mask):
    menu=set(lengths(mask))
    if not any(x+1 in menu or x+2 in menu for x in menu):
        return False
    if a==2:
        return True  # shared parent; the distinct-parent chart is inapplicable
    if b>=3*a-4:
        order=5
        while (order-4)**4<=(b-3)**5:
            order+=1
        order-=order%2
        for x,y,z in product(menu,repeat=3):
            if x>z or x+y+z-4 not in menu or any(dyadic(t) for t in (x+y-2,y+z-2,x+z)):
                continue
            g=chart((x-2,y-2,z-2))
            if len(g)>order:
                continue
            spare,opts=addable_ears(g,menu,order)
            if all(any(u in pair for pair in opts) for u in spare):
                return True
    delta=b-2*a
    small=end_pairs(menu,a,b,delta)
    return bool(small and small & end_pairs(menu,a,b,delta,True))


def refine(d,use_geometry=False):
    fixed=set()
    clauses={}
    while True:
        out=scan(d,frozenset(fixed),clauses)
        add=set()
        new_clause=False
        if out["example"]:
            for leaf in leaves(out["example"]):
                a,b=leaf["leaf"]
                menu=bits(leaf["required"])
                if not any(w&menu==w for w in self_witnesses(a,b)):
                    add.add((a,b))
                    continue
                if use_geometry and not geometry(a,b,menu):
                    allowed=bits(range(a,b+1))
                    for u in lengths(allowed & ~menu):
                        larger=menu|(1<<u)
                        if not geometry(a,b,larger):
                            menu=larger
                    extra=allowed & ~menu
                    row=clauses.setdefault((a,b),set())
                    if extra not in row:
                        row.add(extra)
                        new_clause=True
        if not add and not new_clause:
            out["refined_types"]=sorted(fixed)
            out["geometric_constraints"]={str(k):[list(lengths(t)) for t in v]
                                          for k,v in clauses.items()}
            if out["example"]:
                out["distinct_leaf_menus"]=sorted({tuple(row["required"]) for row in leaves(out["example"])})
            return out
        assert add.isdisjoint(fixed)
        fixed.update(add)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("distances",nargs="+",type=int)
    p.add_argument("--refine",action="store_true")
    p.add_argument("--geometry",action="store_true")
    args=p.parse_args()
    for d in args.distances:
        print(json.dumps(refine(d,args.geometry) if args.refine or args.geometry else scan(d)),flush=True)
