"""Generate exactly the near-extremal trees for a six-vertex feedback set."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from forest_packing import merge,NEG
from pathlib import Path
import json

def catalog(L=7,P=7):
    best={};byL=defaultdict(list);prods=defaultdict(list)
    for l in range(1,L+1):
        if l==1:
            k=(1,0,0,NEG);prods[k].append(());best[k]=1
        def tryit(keys):
            sig=merge(keys,len(keys)==1);k=(l,*sig)
            if sig[0]>P:return
            val=1+sum(best[j]for j in keys)
            best[k]=max(best.get(k,0),val)
            return k
        def groups(left,lo,keys):
            if not left:
                if len(keys)>=2:
                    k=tryit(keys)
                    if k:prods[k].append(tuple(keys))
                return
            for x in range(lo,min(l-1,left)+1):
                for k in byL[x]:
                    if keys and k<keys[-1]:continue
                    if sum(j[1]for j in keys)+k[1]>P:continue
                    groups(left-x,x,keys+[k])
        groups(l,1,[])
        while True:
            pre=dict(best)
            for k in pre:
                if k[0]==l:tryit([k])
            if pre==best:break
        byL[l]=[k for k in best if k[0]==l]
        for k in byL[l]:
            dst=tryit([k])
            if dst:prods[dst].append((k,))
    return best,prods
def graph(t):
    g=[]
    def rec(k,p):
        u=len(g);g.append([])
        if p>=0:g[u].append(p);g[p].append(u)
        for a in k:rec(a,u)
    rec(t,-1)
    return g
def canon(g):
    def go(u,p):return '('+''.join(sorted(go(v,u)for v in g[u]if v!=p))+')'
    return min(go(u,-1)for u in range(len(g)))
def get():
    best,prods=catalog()
    @lru_cache(None)
    def make(k,n):
        if n>best[k]or n<1:return ()
        vals=set()
        for cs in prods[k]:
            available=sum(best[c]for c in cs)
            loss=available+1-n
            if loss<0:continue
            # All reachable top-level shapes have loss <=1 along a branch.
            def splits(rem,j,parts):
                if j==len(cs):
                    if rem:return
                    choices=[make(c,best[c]-w)for c,w in zip(cs,parts)]
                    for ch in product(*choices):vals.add(tuple(sorted(ch)))
                    return
                for w in range(rem+1):splits(rem-w,j+1,parts+[w])
            splits(loss,0,[])
        return tuple(vals)
    out={}
    for n in (35,36):
        for k in best:
            if k[0]!=6 or merge([k],True)[0]>7 or best[k]<n-1:continue
            for a in make(k,n-1):
                g=graph((a,));sig=canon(g);out.setdefault(sig,g)
    return out
if __name__=='__main__':
    trees=get();Path(__file__).with_name('forest_67_trees.json').write_text(json.dumps(list(trees.values())))
    print({n:sum(len(g)==n for g in trees.values())for n in (35,36)})
