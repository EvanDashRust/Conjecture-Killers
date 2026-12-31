"""Reproducible finite exclusion for apex_strand_tree.md.

Only positive pendant trees need be built. Masks use bit i for distance i,
including zero at a possibly marked vertex. Dominance by subset is used
only in the final tree computation. This file has no third-party imports.
"""
from functools import lru_cache

FORBIDDEN=(2,6,14)
CAP=max(FORBIDDEN)
MASK=(1<<(CAP+1))-1


def shift(a,d=1):
    return (a<<d)&MASK


def show(a):
    return '{'+','.join(str(i) for i in range(CAP+1) if (a>>i)&1)+'}'


@lru_cache(maxsize=None)
def compatible(a,b):
    for d in FORBIDDEN:
        for i in range(d+1):
            if a&(1<<i) and b&(1<<(d-i)):
                return False
    return True


def improve(T,a,w):
    if a not in T or w>T[a]:
        T[a]=w
        return True
    return False


def make_symbols(pendants):
    # F over all unions of positive child trees, at the vertex
    # serving as their parent. No assumption on child count.
    possible={0:0}
    while True:
        changed=False
        for a,w in list(possible.items()):
            for b,v in pendants.items():
                if compatible(a,b):
                    changed |= improve(possible,a|b,w+v)
        if not changed:
            break
    symbols={}
    for a,w in possible.items():
        improve(symbols,a,w-1)
        if compatible(a,1):
            improve(symbols,a|1,w+1)
    return symbols


def closure():
    pendants={}
    while True:
        changed=False
        symbols=make_symbols(pendants)
        for a,w in symbols.items():
            if w>0:
                changed |= improve(pendants,shift(a),w)
        if not changed:
            break
    assert all(pendants.get(shift(a),0)>=w for a,w in symbols.items())
    print("positive branches",len(pendants))
    for a in sorted(pendants):
        print(show(a),pendants[a])
    print("symbols",len(symbols))
    for a in sorted(symbols):
        print(show(a),symbols[a])
    assert max(symbols.values())==2
    return symbols


def links(symbols):
    states={(0,0,0)}
    options={}
    k=0
    while states:
        k+=1
        nxt=set()
        for l,r,m in states:
            for a,w in symbols.items():
                if m+w>=-1 and compatible(r,a):
                    nxt.add((l|shift(a,k),shift(r|a),min(0,m+w)))
        options[k+1]={(l,r) for l,r,m in nxt}
        assert all((r,l) in options[k+1] for l,r in options[k+1])
        print("length",k+1,"states",len(nxt),"mask pairs",len(options[k+1]))
        states=nxt
    assert k==20
    return options


def minimal(S):
    A=[]
    for a in sorted(S,key=lambda m:(m.bit_count(),m)):
        if not any((a&b)==b for b in A):
            A.append(a)
    assert all(any((a&b)==b for b in A) for a in S)
    return A


def binary_trees(options,p):
    roots=[0]
    print("odd prime "+str(p) if p else "all nonpowers pooled")
    for h in range(1,6):
        children=minimal({l|shift(a,d)
                          for d,pairs in options.items() if (d%p==0 if p else d&(d-1)!=0)
                          for l,r in pairs for a in roots
                          if compatible(r,a)})
        roots=minimal({a|b for a in children for b in children if compatible(a,b)})
        print("height",h,"children",len(children),"roots",len(roots))
        if not roots:
            break
    assert not roots


if __name__=="__main__":
    options=links(closure())
    for p in (3,5,7,11,13,17,19):
        binary_trees(options,p)
    binary_trees(options,0)
    print("No depth-five tree satisfies the stated conditions.")
