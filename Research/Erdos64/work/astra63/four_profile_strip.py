"""Enumerate dyadic-free open physical rectangles for the four certified transit profiles."""
from itertools import permutations,product
from collections import Counter

# Port labels left, rung, right. A turn indexed by the port left out.
B=(0,0); T=(1,2); S=(2,6); U=(3,6); V=(3,14); W=(5,14)
choices=sorted(set(p for tri in [(B,)*3,(T,)*3,(S,S,U),(V,V,W)] for p in permutations(tri)))
def rung(places):
    # Closed left tip uses rung/right (omits left); interior omits rung.
    return tuple(tuple(sum(l[k][side] for l in places) for side in (0,1)) for k in range(3))
columns=sorted({rung(p) for p in product(choices,repeat=2)})
def has_power(pair):
    a,b=pair
    return (1<<max(2,(a-1).bit_length())) <= b
def extend(old,new):
    left,trans,right=new
    if any(has_power((a+right[0],b+right[1])) for a,b in old):
        return
    spans=[(a+trans[0]+2,b+trans[1]+2) for a,b in old]
    spans.append((left[0]+4,left[1]+4))
    return tuple(spans)
def main():
    states={():()}
    for depth in range(1,40):
        nxt={}
        for spans,w in states.items():
            for c in columns:
                s=extend(spans,c)
                if s is not None:
                    nxt.setdefault(s,w+(c,))
        print("columns",depth,"states",len(nxt),flush=True)
        if not nxt:
            print("last witness indices",[columns.index(c) for c in next(iter(states.values()))])
            return
        states=nxt
if __name__=="__main__":
    main()
