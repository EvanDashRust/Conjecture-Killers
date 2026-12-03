"""Test the local residue obstruction in clean sections, exactly on input lists."""
from collections import Counter
from itertools import combinations
from math import gcd
from functools import reduce
from bead_transfers import HERE,graph6,neighbors,three_connected
from paired_beads import passages
import sys


def offenders(adj):
    full=(1<<len(adj))-1
    bad=set()
    for s,row in enumerate(adj):
        def extend(v,visited,n):
            if n in (4,8) and adj[v]>>s&1:bad.add(visited)
            if n==8:return
            for w in neighbors(adj[v]&~visited&(full<<(s+1))):
                extend(w,visited|(1<<w),n+1)
        extend(s,1<<s,1)
    return sorted(bad,key=int.bit_count)


def caps(adj,u,v):
    a,b=neighbors(adj[u]&~(1<<v))
    lengths=set()
    def walk(s,mask,k):
        if s==b:
            lengths.add(k)
            return
        for w in neighbors(adj[s]&~mask):
            walk(w,mask|(1<<w),k+1)
    walk(a,(1<<u)|(1<<v)|(1<<a),0)
    return lengths


def test(n):
    tally=Counter()
    bad=[]
    for line in (HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines():
        _,edges=graph6(line)
        adj=[0]*n
        for u,v in edges:adj[u]|=1<<v;adj[v]|=1<<u
        masks=offenders(adj)
        live=[(u,v) for u,v in edges if all(m&((1<<u)|(1<<v)) for m in masks)]
        if not live or not three_connected(adj):continue
        for u,v in live:
            w=passages(adj,u,v)
            step=reduce(gcd,(k-w[0] for k in w),0)
            charge=gcd(w[0]+2,step)
            tally[(step,charge)]+=1
            if step%4==0 and len(w)>1:
                bad.append((line,u,v,w,sorted(caps(adj,u,v)),sorted(caps(adj,v,u))))
    print(n,'clean sections by (difference gcd,charge gcd)',dict(sorted(tally.items())),
          'first pure 4-step witnesses',bad[:2],flush=True)


if __name__=='__main__':
    for n in map(int,sys.argv[1:]):test(n)
