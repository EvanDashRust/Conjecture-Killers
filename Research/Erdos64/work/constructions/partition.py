"""General locally-injective vertex quotients. Pair variables describe the
whole equivalence relation. Wedges in the original graph impose uniqueness
of a common neighbor in every square-free quotient.
"""
from itertools import combinations
from collections import defaultdict
from pathlib import Path
from fold import paths,find_cycles,graph6,HERE
from multifold import Pairs,ordered
from random import Random

class Quotient(Pairs):
    def __init__(self,adj):
        self.n=len(adj);self.adj=adj
        bad={(p[0],p[-1]) for d in (1,2,4) for p in paths(adj,d)}
        self.pairs=[p for p in combinations(range(self.n),2) if p not in bad]
        self.index={p:i+1 for i,p in enumerate(self.pairs)}
        self.num=len(self.pairs)
        self.clauses=set()
        degrees=defaultdict(list)
        for a,b in self.pairs:degrees[a].append(b);degrees[b].append(a)
        for u,ns in degrees.items():
            for a,b in combinations(ns,2):self.add([-self.idx(a,u),-self.idx(b,u),self.idx(a,b)])
        for path in paths(adj,8):
            anchor=self.idx(path[0],path[-1])
            if anchor:
                self.add([-anchor]+[self.idx(a,b) for a,b in combinations(path[:-1],2)])
        wedges=list(paths(adj,2))
        for (a,b,c),(x,y,z) in combinations(wedges,2):
            if b==y:continue
            for x0,z0 in ((x,z),(z,x)):
                if a!=x0 and not self.idx(a,x0):continue
                if c!=z0 and not self.idx(c,z0):continue
                self.add([-self.idx(a,x0),-self.idx(c,z0),self.idx(b,y)])
        print('setup',self.num,len(self.clauses),flush=True)

    def quotient(self,folds):
        parent=list(range(self.n))
        def root(a):
            while a!=parent[a]:a=parent[a]
            return a
        for u,v in folds:parent[root(v)]=root(u)
        parent=[root(a) for a in range(self.n)]
        assert len(folds)==sum(parent[a]==parent[b] for a,b in combinations(range(self.n),2))
        origins={};g=[set()for i in parent]
        for u,row in enumerate(self.adj):
            for v in row:
                a,b=parent[u],parent[v]
                g[a].add(b);origins[a,b]=(u,v)
        assert all(not row or len(row)>=3 for row in g)
        return g,origins

def run(path,rounds=200):
    adj=graph6(path.read_text());n=len(adj)
    M=Quotient(adj)
    rng=Random(125013)
    # Find geographically spread existing 32-cycles, by changing root ordering.
    for rep in range(25):
        perm=list(range(n));rng.shuffle(perm)
        inv=[0]*n
        for a,b in enumerate(perm):inv[b]=a
        g=[set()for a in adj]
        for a,row in enumerate(adj):g[perm[a]].update(perm[b] for b in row)
        for cyc in find_cycles(g,32,12):
            M.add([M.idx(inv[a],inv[b]) for a,b in combinations(cyc,2)])
    print('seeded',len(M.clauses),flush=True)
    for it in range(rounds):
        eq=M.find(path.stem+'-partitions')
        if eq is None:print('UNSAT',it,len(M.clauses),flush=True);return
        g,org=M.quotient(eq)
        start=len(M.clauses);count=0; order=sum(bool(row) for row in g)
        for length in (4,8,16,32,64):
            if length>order:break
            for cyc in find_cycles(g,length,80):
                M.cut(cyc,org);count+=1
            if count:break
        if it%2==0:print('round',it,'order',order,'length',length,'cuts',len(M.clauses)-start,flush=True)
        if count==0:print('WIN',eq,flush=True);return
        assert len(M.clauses)>start
    print('inconclusive',len(M.clauses),flush=True)
if __name__=='__main__':
    import sys
    run(Path(sys.argv[1]))
