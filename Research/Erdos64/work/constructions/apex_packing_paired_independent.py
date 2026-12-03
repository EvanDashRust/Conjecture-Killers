"""Paired rooted-tree optimization of all eligible and leaf-free P3 packings.

Profiles carry 3 ABSOLUTE values per score, for a packed subtree, its root
delivered to its parent as a P3 endpoint, or its root delivered as a P3
middle with an already chosen child endpoint. Each complete packing scores
32 per route minus one per routed forest branch as middle on the first
coordinate. The second counts only routes between degree-two endpoints.
"""
from collections import defaultdict
import sys
from itertools import combinations_with_replacement
INVALID = -1000000

def extend(children, degree, index):
    overall=sum(c[index] for c in children)
    may_end = degree<=2 if index==0 else degree==2
    w=32-(degree>=3) if index==0 else 1
    # A P3 through root has its middle at root, OR one of its child roots.
    endpoint_up = overall if may_end else INVALID
    midpoint_up = INVALID
    optimum = overall
    for i,ci in enumerate(children):
        if may_end and ci[index+2]>=0:
            optimum=max(optimum,overall-ci[index]+ci[index+2])
        if ci[index+1]<0:continue
        one=overall-ci[index]+ci[index+1]+w
        midpoint_up=max(midpoint_up,one)
        for cj in children[:i]:
            if cj[index+1]>=0:
                optimum=max(optimum,one-cj[index]+cj[index+1])
    return optimum,endpoint_up,midpoint_up

def build(children,degree):
    return extend(children,degree,0)+extend(children,degree,3)

def calculate(L=6,first=254,second=7):
    exact={}; buckets=defaultdict(list); whole={(1,0,0):1}
    for leaves in range(1,L+1):
        table={}
        def save(ch,order):
            key=build(ch,len(ch)+1)
            if key[0]>first or key[3]>second:return
            if order>table.get(key,0):table[key]=order
        if leaves==1:save([],1)
        def multisets(rem,chosen,order,s1,s2):
            if not rem:
                if len(chosen)>=2:save([entry[1]for entry in chosen],order+1)
                return
            lower=chosen[-1][0] if chosen else 1
            for t in range(lower,min(rem,leaves-1)+1):
                for key,n in buckets[t]:
                    if chosen and (t,key)<chosen[-1]:continue
                    if s1+key[0]>first or s2+key[3]>second:continue
                    multisets(rem-t,chosen+[(t,key)],order+n,s1+key[0],s2+key[3])
        multisets(leaves,[],0,0,0)
        while True:
            old=dict(table)
            for key,n in old.items():save([key],n+1)
            if old==table:break
        buckets[leaves]=list(table.items())
        if leaves<L:
            for key,n in table.items():
                top=build([key],1)
                if top[0]<=first and top[3]<=second:
                    sig=leaves+1,top[0],top[3]
                    whole[sig]=max(whole.get(sig,0),n+1)
    forest={(0,0,0):0}
    for count in range(1,L+1):
        for (l,p,q),n in whole.items():
            if l>count:continue
            for (a,b,c),v in list(forest.items()):
                if l+a==count and b+p<=first and c+q<=second:
                    k=count,b+p,c+q
                    forest[k]=max(forest.get(k,0),n+v)
    return max(forest.values()), max((v,k)for k,v in forest.items()if k[0]==6), {i:len(v)for i,v in buckets.items()}

if __name__=='__main__':print(calculate(),flush=True)
