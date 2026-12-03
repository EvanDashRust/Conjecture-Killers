"""Try simultaneous distance-3 pair identifications, with at most k pairs.

Each counterexample cycle is lifted to original edges. Keeping those switches
in place while all other distinct cycle positions stay distinct forces that
same cycle, hence supplies a sound clause for the entire search.
"""
from itertools import combinations
from collections import defaultdict
from pathlib import Path
from random import Random
import subprocess
from fold import HERE,CADICAL,paths,find_cycles,graph6

def ordered(a,b):return (a,b) if a<b else (b,a)

class Pairs:
    def __init__(self,adj,k):
        n=len(adj)
        self.adj=adj;self.n=n
        bad=set()
        for d in (1,2,4):
            bad.update((p[0],p[-1]) for p in paths(adj,d))
        pairs=[(u,v) for u,v in combinations(range(n),2) if (u,v) not in bad]
        self.index={p:i+1 for i,p in enumerate(pairs)}
        self.pairs=pairs
        self.num=len(pairs)
        self.clauses=set()
        for u in range(n):
            self.bound([i for p,i in self.index.items() if u in p],1)
        if k>0:self.bound(list(self.index.values()),k)
        for path in paths(adj,8):
            anchor=self.idx(path[0],path[-1])
            if anchor:
                self.add([-anchor]+[self.idx(u,v) for u,v in combinations(path[1:-1],2)])
        print('initial',self.n,len(self.pairs),'vars',self.num,'clauses',len(self.clauses),flush=True)

    def idx(self,a,b):return self.index.get(ordered(a,b),0)

    def add(self,cl):
        self.clauses.add(tuple(sorted(set(i for i in cl if i))))

    def bound(self,vals,k):
        """Sequential threshold counter, forces at most k true vals."""
        if k>=len(vals):return
        prev=[]
        for i,x in enumerate(vals):
            nxt=list(range(self.num+1,self.num+1+min(i+1,k)))
            self.num+=len(nxt)
            self.add([-x,nxt[0]])
            for j,a in enumerate(prev):
                self.add([-a,nxt[j]])
                self.add([-x,-a]+([nxt[j+1]] if j+1<len(nxt) else []))
            prev=nxt

    def find(self,name):
        path=HERE/(name+'.cnf')
        with path.open('w')as out:
            print('p cnf',self.num,len(self.clauses),file=out)
            for c in self.clauses:print(*c,0,file=out)
        proc=subprocess.run([str(CADICAL),'--quiet',str(path)],capture_output=True,text=True)
        if proc.returncode==20:return None
        assert proc.returncode==10,(proc.stdout,proc.stderr)
        M={int(w) for l in proc.stdout.splitlines() if l.startswith('v ') for w in l.split()[1:]}
        return [p for i,p in enumerate(self.pairs,1) if i in M]

    def quotient(self,folds):
        parent=list(range(self.n))
        for u,v in folds:parent[v]=u
        origins={}
        graph=[set() for _ in parent]
        for a,row in enumerate(self.adj):
            for b in row:
                u,v=parent[a],parent[b]
                graph[u].add(v)
                origins[u,v]=(a,b)
        assert all(not nbr or len(nbr)>=3 for nbr in graph)
        return graph,origins

    def cut(self,cyc,origins):
        edges=[origins[a,cyc[(j+1)%len(cyc)]] for j,a in enumerate(cyc)]
        positions=[set((edges[j-1][1],e[0])) for j,e in enumerate(edges)]
        switches=[self.idx(*s) for s in positions if len(s)==2]
        assert all(switches)
        collisions=[self.idx(a,b) for u,v in combinations(positions,2) for a in u for b in v]
        self.add([-j for j in switches]+collisions)

def main(path,k,rounds):
    graph=graph6(path.read_text())
    n=len(graph)
    M=Pairs(graph,k)
    name=path.stem+f'-pairs-{k}'
    lengths=[1<<s for s in range(2,n.bit_length())]
    rng=Random(421009)
    for d in lengths:
        if d<32:
            for c in find_cycles(graph,d,500): M.add([M.idx(a,b) for a,b in combinations(c,2)])
            continue
        for rep in range(30):
            # Relabel roots, not merely their adjacency lists: this avoids
            # learning hundreds of cycles from the same part of the graph.
            perm=list(range(n));rng.shuffle(perm)
            relabeled=[set() for x in graph]
            for x, nbr in enumerate(graph):
                relabeled[perm[x]].update(perm[y] for y in nbr)
            inv=[0]*n
            for a,b in enumerate(perm):inv[b]=a
            for cyc in find_cycles(relabeled,d,10):
                M.add([M.idx(inv[a],inv[b]) for a,b in combinations(cyc,2)])
        break
    for it in range(rounds):
        folds=M.find(name)
        if folds is None:
            print('UNSAT',it,len(M.clauses),flush=True);return
        g,origin=M.quotient(folds)
        before=len(M.clauses);ncy=0
        for d in lengths:
            if d>n-len(folds): break
            for c in find_cycles(g,d,100):
                ncy+=1
                M.cut(c,origin)
            if ncy:break
        if it%5==0:print('round',it,'folds',len(folds),'length',d,'new',len(M.clauses)-before,flush=True)
        if ncy==0:print('WIN',folds,flush=True);return
        assert len(M.clauses)>before
    print('unfinished',len(M.clauses),flush=True)

if __name__=='__main__':
    import sys
    main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
