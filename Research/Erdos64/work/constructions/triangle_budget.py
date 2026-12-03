"""Count triangles exactly while enumerating edge-stripped width-five fragments.

Joins introduce no triangle because both sides have an independent bag. A
forget adds a star centered at x. For each selected neighbor y it creates a
triangle precisely when the old fragment had a two-edge path x--w--y. There
is at most one such w since C4 is forbidden. No two added star edges can lie
in a triangle since its two other endpoints are nonadjacent in the old bag.
"""
from collections import Counter,deque
from itertools import combinations
from time import perf_counter
import sys
from native_tree import Algebra


def search(n,target,limit,cubic,cap,timeout):
    algebra=Algebra(n,target,True)
    base=(0,algebra.empty);states=[base];seen={base};factors=[[]for _ in range(limit+1)];used=set()
    q=deque();t=perf_counter();joins=0
    def add(k,s,f):
        if s is None:return
        key=k,s
        if key not in seen:seen.add(key);states.append(key)
        if f and key not in used:used.add(key);factors[k].append(s);q.append(key)
    def join(l,u,k,v):
        nonlocal joins
        joins+=1
        if cubic and sum(algebra.degrees(u))+sum(algebra.degrees(v))>3*n:return
        for w in algebra.attach(u,v,cubic):add(l+k,w,False)
    for i,(l,u) in enumerate(states):
        ds=algebra.degrees(u)
        if i and all(d in (0,3)for d in ds):
            print('COMPLETION',l,i,len(states),flush=True);return
        rows=algebra.format.unpack(u)
        for x in range(n):
            neighbors=[j for j in range(n)if j!=x and(not cubic or ds[j]<3)]
            close={j for j in neighbors if rows[algebra.ids[(((min(x,j),max(x,j)),),0)]]&4}
            lo=max(0,3-ds[x]);hi=min(lo,len(neighbors)) if cubic else len(neighbors)
            for count in range(lo,hi+1):
                for ns in combinations(neighbors,count):
                    triangles=l+sum(j in close for j in ns)
                    if triangles<=limit:add(triangles,algebra.factor(u,x,ns,cubic),True)
        while q:
            k,v=q.popleft()
            for ll,old in states[1:i]:
                if ll+k<=limit:join(ll,old,k,v)
        if i:
            for k in range(limit-l+1):
                for f in factors[k]:join(l,u,k,f)
        if i%100==0 or i+1==len(states):
            print(i+1,len(states),len(used),joins,round(perf_counter()-t,2),flush=True)
        if len(states)>cap or perf_counter()-t>timeout:
            print('BUDGET LIMITED',flush=True);return
    print('EXHAUSTED',sorted(Counter(k for k,s in states).items()),flush=True)


if __name__=='__main__':
    search(6,int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic',int(sys.argv[4]),int(sys.argv[5]))
