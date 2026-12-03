"""Eliminate a proposed folded pair when its dyadic paths need too many
other disjoint folded pairs to block them. Survivor pruning iterates to a
fixed point; all negative tests are necessary conditions only.
"""
from collections import Counter
from itertools import combinations
from random import Random
from pathlib import Path
from fold import paths,graph6,HERE
from multifold import ordered
import json

class Constraints:
    def __init__(self,adj,cap=60):
        self.adj=adj
        self.cap=cap
        self.n=len(adj)
        forbidden={(p[0],p[-1]) for d in (1,2,4) for p in paths(adj,d)}
        self.pairs=[p for p in combinations(range(len(adj)),2) if p not in forbidden]
        self.ids={p:i for i,p in enumerate(self.pairs)}
        self.pair=[[0]*self.n for _ in adj]
        self.incident=[0]*self.n
        for i,(a,b) in enumerate(self.pairs):
            bit=1<<i
            self.pair[a][b]=self.pair[b][a]=bit
            self.incident[a]|=bit;self.incident[b]|=bit
        self.exclusion=[self.incident[a]|self.incident[b] for a,b in self.pairs]
        self.requests=[[] for _ in self.pairs]
        self.count=[0]*len(self.pairs)
        self.rng=Random(5190901)

    def add(self,p):
        ix=self.ids.get(ordered(p[0],p[-1]))
        if ix is None:return
        n=self.count[ix]+1
        self.count[ix]=n
        rows=self.requests[ix]
        if len(rows)>=self.cap:
            replace=self.rng.randrange(n)
            if replace>=self.cap:return
        else:replace=None
        mask=0
        for s in range(1,len(p)-1):
            row=self.pair[p[s]]
            for v in p[s+1:-1]:mask |= row[v]
        if replace is None:rows.append(mask)
        else:rows[replace]=mask

    def possible(self,mask,rows,slots):
        if not rows:return True
        if slots==0:return False
        restricted=[r&mask for r in rows]
        small=min(restricted,key=int.bit_count)
        if not small:return False
        if slots==1:
            common=small
            for r in restricted:common&=r
            return bool(common)
        while small:
            bit=small&-small;small^=bit
            i=bit.bit_length()-1
            unmet=[r for r in restricted if r&bit==0]
            if self.possible(mask&~self.exclusion[i],unmet,slots-1):return True
        return False

    def prune(self,k):
        mask=(1<<len(self.pairs))-1
        while True:
            pruned=mask
            for i,rows in enumerate(self.requests):
                if (mask>>i)&1 and not self.possible(mask&~self.exclusion[i],rows,k-1):pruned&=~(1<<i)
            print('k',k,'pairs remaining',pruned.bit_count(),flush=True)
            if pruned==mask:break
            mask=pruned
        return [p for i,p in enumerate(self.pairs) if (mask>>i)&1]

if __name__=='__main__':
    import sys
    g=graph6(Path(sys.argv[1]).read_text())
    model=Constraints(g)
    for d in (8,16):
        for p in paths(g,d):model.add(p)
        print('paths',d, 'stored',sum(map(len,model.requests)),flush=True)
    for k in (1,2,3,4):
        remaining=model.prune(k)
        print('fixed point',k,len(remaining),flush=True)
        json.dump(remaining,(HERE/f'eligible{k}.json').open('w'))
