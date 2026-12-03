"""Enumerate grounded cyclic voltage covers of a three-port block.
The spanning-tree voltages are zero; non-tree edge residues are free.
A closed bounded-degree block is tested for actual simple cycles.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import json
from parity_search import graph6,bits
from rung_paths import findcycle

LIB={'A7':'FANTO','B7':'FCS~?','A8':'GCQbeW','B8':'GCQeJo','H15':'N???GgIcAOEAIA`OGS?',
     'K4s':'D]s','K4':'C~'}


def wiring(g):
    n=len(g);parent=list(range(n));tree=[];chords=[]
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for x,row in enumerate(g):
        for y in bits(row):
            if x>=y:continue
            a,b=root(x),root(y)
            if a==b:chords.append((x,y))
            else:tree.append((x,y));parent[a]=b
    assert len(tree)==n-1
    return tree,chords


def cover(n,tree,chords,q,word):
    h=[0]*(q*n)
    for (u,v),s in list(zip(tree,[0]*len(tree)))+list(zip(chords,word)):
        for i in range(q):
            a,b=u*q+i,v*q+(i+s)%q;h[a]|=1<<b;h[b]|=1<<a
    return h


def run(name,q):
    g=graph6(LIB[name]);tree,chords=wiring(g);clean=[];hist=Counter()
    for word in product(range(q),repeat=len(chords)):
        if word>tuple((-x)%q for x in word):continue
        h=cover(len(g),tree,chords,q,word)
        p=4
        while p<=len(h) and findcycle(h,p) is None:p*=2
        if p>len(h):clean.append(word)
        else:hist[p]+=1
    return dict(name=name,modulus=q,tree=tree,chords=chords,clean=clean,histogram=hist)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('name',choices=list(LIB));ap.add_argument('q',type=int)
    ap.add_argument('out',type=Path);args=ap.parse_args();res=run(args.name,args.q)
    args.out.write_text(json.dumps(res));print(args.name,args.q,'clean',len(res['clean']),res['histogram'])
