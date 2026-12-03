"""Finite certificate for square- and octagon-free unary chains with clean marks."""

from collections import Counter
import argparse
import json
from apex_r_contexts import cycle_in_augmented, generate


def unary_types(g, rigid):
    # A type is (kind, outer residue, inner residue, order, inner left/right, real edges).
    for length in (1,2,3):
        yield ("P",length%g,length%g,2,0,1,((0,1,length),))
    for a in range(4):
        for c in range(4):
            if a+c==0:
                continue
            left,right,n=0,1,2
            links=[]
            if a:
                left=n; n+=1; links.append((0,left,a))
            if c:
                right=n; n+=1; links.append((1,right,c))
            for v in range(g):
                yield ("S",(a+c+v)%g,v,n,left,right,tuple(links))
    for rg,u,v,n,x,y,edges in rigid:
        if rg==g:
            yield ("R",u,v,n,x,y,edges)
            yield ("R",u,v,n,y,x,edges)


def check(g, rigid, cutoff):
    types=list(unary_types(g,rigid))
    counts=Counter()
    longest=[]
    def explore(n, left, right, real, previous, residue, word):
        nonlocal longest
        counts[len(word)] += 1
        if len(word)>len(longest):
            longest=word
        if len(word)==cutoff:
            return
        for i,(kind,u,v,size,x,y,edges) in enumerate(types):
            if residue is not None and residue!=u or kind==previous and kind in ("P","S"):
                continue
            labels=[left,right]+list(range(n,n+size-2))
            new_order=n+size-2
            nx,ny=labels[x],labels[y]
            links=real+tuple((labels[p],labels[q],ell) for p,q,ell in edges)
            if not cycle_in_augmented(new_order,links,{0,1,nx,ny}):
                explore(new_order,nx,ny,links,kind,v,word+[i])
    explore(2,0,1,(),None,None,[])
    return dict(g=g,counts=dict(sorted(counts.items())),cutoff=cutoff,
                saturated=len(longest)<cutoff,longest_example=[types[i][:7] for i in longest])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cutoff",type=int,default=9)
    args=p.parse_args()
    rigid=generate()
    for g in range(3,10):
        print(json.dumps(check(g,rigid,args.cutoff)),flush=True)
