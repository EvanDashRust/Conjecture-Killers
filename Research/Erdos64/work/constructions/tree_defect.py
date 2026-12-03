"""Check for a width-three graph with only two degree defects.

Root a decomposition at a bag containing one exceptional vertex, then allow
one forgotten vertex of degree two.  Every other forgotten vertex must have
degree >=3.  An exceptional state can join only an ordinary one; two
exceptional branches would exceed the budget.  The complete graph may have
one additional degree defect (a nonisolated bag vertex of degree one or two).
"""
from collections import defaultdict
from time import perf_counter
import sys
from tree_search import canonical,overlay,forget,orientations,edge_mask,dominates


class Pool:
    def __init__(self):
        self.states = []
        self.seen = set()
        self.groups = defaultdict(list)

    def add(self,s):
        if s is None or s in self.seen:
            return
        self.seen.add(s)
        key = s[0],edge_mask(s[1])
        if any(dominates(o,s) for o in self.groups[key]):
            return
        self.groups[key].append(s)
        self.states.append(s)


def search(n,target,cap,sec):
    plain,one = Pool(),Pool()
    t = perf_counter()
    plain.add(canonical((1,1)+(0,)*(n-2),{(((0,1),),0):2}))
    for i,s in enumerate(plain.states):
        for j,d in enumerate(s[0]):
            if d==3:
                plain.add(forget(s,j))
            if d==2:
                one.add(forget(s,j))
        for o in plain.states[:i+1]:
            for u in orientations(o):
                plain.add(overlay(s,u,target,False))
    print('ordinary closed',len(plain.states),'exceptional seeds',len(one.states),flush=True)
    for i,s in enumerate(one.states):
        if sum(d in (1,2) for d in s[0])<=1:
            print('COMPLETABLE',i,len(one.states),s,flush=True)
            return
        for j,d in enumerate(s[0]):
            if d==3:
                one.add(forget(s,j))
        for o in plain.states:
            for u in orientations(o):
                one.add(overlay(s,u,target,False))
        if i%50==0:
            print(i,len(one.states),len(one.seen),round(perf_counter()-t,2),flush=True)
        if len(one.states)>cap or perf_counter()-t>sec:
            print('BUDGET LIMITED',flush=True)
            return
    print('EXHAUSTED',len(one.states),len(one.seen),round(perf_counter()-t,2),flush=True)


if __name__=='__main__':
    search(4,16,16000,1200)
