"""Exact tree DP: order at fixed leaf count and max disjoint eligible P3 packing.
A length-two path is eligible when both endpoints have forest degree <=2.
At each DP state keep maximum tree order (and optional witness) only.
"""
from functools import lru_cache
from itertools import combinations_with_replacement
import sys
NEG=-999

def merge(row,eligible,leaf=False):
    base=sum(k[1] for k in row)
    A=sorted([k[2] for k in row if k[2]!=NEG],reverse=True)
    B=[k[3] for k in row if k[3]!=NEG]
    gain=max(0,32+int(leaf)+max(B) if B and eligible else 0,
             32+sum(A[:2]) if len(A)>=2 else 0)
    return (base+gain,int(leaf)-gain if eligible else NEG,A[0]-gain if A else NEG)
def run(L,P):
    # Handle arbitrary many children by packing their contribution into
    # a state recording largest two port qualities and largest open center.
    trees={};byL={};forest={(0,0):0};choices={}
    for l in range(1,L+1):
        entries={}
        def put(sig,n,desc):
            if sig[0]<=P and n>entries.get(sig,0):
                entries[sig]=n;choices[l,*sig]=desc
        if l==1:put((0,1,NEG),1,())
        # Root with two or more children: all child leaf counts smaller.
        # Their complete packs are disjoint. Number of children <=l.
        def groups(left,lo,keys):
            if not left:
                if len(keys)>=2:
                    put(merge(keys,False),1+sum(trees[k]for k in keys),tuple(keys))
                return
            for x in range(lo,min(l-1,left)+1):
                for k in byL[x]:
                    if keys and k<keys[-1]:continue
                    if sum(j[1]for j in keys)+k[1]>P:continue
                    groups(left-x,x,keys+[k])
        groups(l,1,[])
        # Unary extensions, with one eligible endpoint. Saturate to fixed point.
        while True:
            last=dict(entries)
            for sig,n in last.items():
                k=(l,*sig);put(merge([k],True),n+1,(k,))
            if last==entries:break
        for k,n in entries.items():trees[l,*k]=n
        byL[l]=[(l,*k)for k in entries]
    # Represent each nontrivial unrooted tree by choosing a real leaf as root.
    whole={(1,0):1}
    for k,n in trees.items():
        l=k[0]+1;p=merge([k],True,True)[0]
        if l<=L and p<=P:whole[l,p]=max(whole.get((l,p),0),n+1)
    for l in range(1,L+1):
        for p in range(P+1):
            vals=[n+forest[l-k,p-j]for (k,j),n in whole.items()if k<=l and j<=p and (l-k,p-j)in forest]
            if vals:forest[l,p]=max(vals)
    return max(forest.values()),forest,whole
if __name__=='__main__':
 for k in map(int,sys.argv[1:]):
    n,F,W=run(k,32*k+2)
    print('leaf and packing caps',k,'exact max order',n,'states achieving',[(l,p)for (l,p),v in F.items()if v==n],flush=True)
