"""Classify shallow tree metrics of inactive contacts around one vertex.

Vertices are words in the cubic tree with the empty root. Leaves on C
are indexed along a cyclic arc, normalized to a left endpoint at zero.
"""
from collections import Counter
import argparse
import itertools

def distance(a,b):
    common=0
    for u,v in zip(a,b):
        if u!=v:break
        common+=1
    return len(a)+len(b)-2*common

def profiles(depth):
    words=[(u,) + rest for d in range(1,depth+1) for u in range(3)
           for rest in itertools.product(range(2),repeat=d-1)]
    good=lambda n: any(2*n<=p<=3*n for p in [4,8,16,32,64])
    spectra={}
    def go(layout):
        levels=tuple(sum(len(w)==d for t,w in layout) for d in range(1,depth+1))
        spectra.setdefault(levels,layout)
        for j in range(layout[-1][0]+1,2*depth+1):
            seen=set()
            for b in words:
                if all(a!=b and a!=b[:len(a)] and b!=a[:len(b)] and a[:-1]!=b[:-1]
                       and j-i<=distance(a,b) and not good(j-i+distance(a,b)) for i,a in layout):
                    profile=(len(b),tuple(distance(a,b) for i,a in layout))
                    if profile in seen:continue
                    seen.add(profile)
                    go(layout+[(j,b)])
    for d in range(1,depth+1):
        go([(0,(0,)*d)])
    return spectra

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('depth',type=int)
    args=parser.parse_args()
    data=profiles(args.depth)
    for key,layout in data.items():
        if not any(key!=k and all(a<=b for a,b in zip(key,k)) for k in data):
            print(key,layout)
