"""Exact finite enumeration of low-degree covers, including nonregular ones.

Ground a spanning tree and quotient simultaneous conjugation by assigning the
first chord one cycle-type representative. All remaining permutations occur.
"""
from collections import Counter
from itertools import permutations,product
from pathlib import Path
import argparse,json
from pole_covers import LIB,graph6,wiring,findcycle


def ctype(a):
    seen=set();out=[]
    for i in range(len(a)):
        if i in seen:continue
        t=0
        while i not in seen:seen.add(i);t+=1;i=a[i]
        out.append(t)
    return tuple(sorted(out))


def run(name,n):
    g=graph6(LIB[name]);tree,chords=wiring(g);perms=list(permutations(range(n)))
    reps={};multiplicity=Counter()
    for i,p in enumerate(perms):
        key=ctype(p);reps.setdefault(key,i);multiplicity[key]+=1
    id=perms[0];hist=Counter();clean=[]
    def create(choices):
        h=[0]*(n*len(g))
        for (a,b),p in list(zip(tree,[id]*len(tree)))+list(zip(chords,choices)):
            for i,j in enumerate(p):
                v,w=a*n+i,b*n+j;h[v]|=1<<w;h[w]|=1<<v
        return h
    for key,rep in reps.items():
        for tail in product(range(len(perms)),repeat=len(chords)-1):
            word=(rep,)+tail;h=create([perms[i] for i in word]);length=4
            while length<=len(h) and findcycle(h,length) is None:length*=2
            if length>len(h):clean.append(word)
            else:hist[length]+=multiplicity[key]
    return dict(name=name,n=n,chords=chords,representatives_clean=clean,
                grounded=len(perms)**len(chords),first_dyadic=dict(hist))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('name');ap.add_argument('n',type=int);ap.add_argument('out',type=Path)
    a=ap.parse_args();res=run(a.name,a.n);a.out.write_text(json.dumps(res));print(a.name,a.n,len(res['representatives_clean']),res['first_dyadic'])
