"""Search for a counterexample by identifying a set of distance-3 vertices.

If a power-of-two cycle survives at the hub after folding, it lifts to either
an old cycle hit zero/one time, or to a path with selected ends and no selected
interior. These yield necessary clauses for every solution, allowing exact
incremental elimination. Simple short-path clauses are precomputed.
"""
from collections import deque,Counter
from itertools import combinations
import subprocess, json, shutil
from pathlib import Path

HERE=Path(__file__).parent
CADICAL=next((Path.home()/'.elan/toolchains').glob('*/bin/cadical.exe'))

def graph6(code):
    digits=[ord(c)-63 for c in code.strip()]
    if digits[0]==63:
        n=digits[1]*4096+digits[2]*64+digits[3]; digits=digits[4:]
    else:n=digits.pop(0)
    adj=[set() for _ in range(n)]
    k=0
    for i in range(n):
        for j in range(i):
            if digits[k//6] & (32>>(k%6)):
                adj[i].add(j);adj[j].add(i)
            k+=1
    return adj

def fold(adj, S):
    n=len(adj)
    graph=[set() for i in range(n+1)]
    around={}
    for a,row in enumerate(adj):
        for b in row:
            if a in S:
                assert b not in S
                assert b not in around
                around[b]=a
            if a<b:
                u=n if a in S else a;v=n if b in S else b
                graph[u].add(v);graph[v].add(u)
    return graph,around

def find_cycles(adj,n,limit):
    count=0
    for root in range(len(adj)):
        if not adj[root]:continue
        dist={root:0};todo=deque([root])
        while todo:
            u=todo.popleft()
            for v in adj[u]:
                if v>=root and v not in dist:
                    dist[v]=dist[u]+1;todo.append(v)
        path=[root]
        def dfs(u,seen):
            if len(path)==n:
                if root in adj[u] and path[1]<path[-1]:yield tuple(path)
                return
            for v in adj[u]:
                if v>root and not (seen>>v)&1 and dist[v]<=n-len(path):
                    path.append(v)
                    yield from dfs(v,seen|(1<<v))
                    path.pop()
        for cyc in dfs(root,1<<root):
            yield cyc
            count+=1
            if count>=limit:return

def paths(adj, length):
    for a in range(len(adj)):
        t=[a]
        def dfs(u,seen):
            if len(t)==length+1:
                if t[-1]>a:yield tuple(t)
                return
            for v in adj[u]:
                if (seen>>v)&1==0:
                    t.append(v)
                    yield from dfs(v,seen|1<<v)
                    t.pop()
        yield from dfs(a,1<<a)

class Model:
    def __init__(self,adj):
        self.adj=adj
        n=len(adj)
        self.clauses=set()
        self.incompat=[set() for _ in adj]
        for d in (1,2,4):
            for p in paths(adj,d):
                a,b=p[0],p[-1]
                self.incompat[a].add(b);self.incompat[b].add(a)
                self.add((-a-1,-b-1))
        for p in paths(adj,8):self.cut_path(p)
        print('initial conflicts',sum(map(len,self.incompat))//2,
              'all clauses',len(self.clauses),flush=True)

    def add(self,lits):
        self.clauses.add(tuple(sorted(set(lits))))

    def cut_path(self,p):
        a,b=p[0],p[-1]
        if b in self.incompat[a]:return
        possible=[v+1 for v in p[1:-1] if v not in self.incompat[a] and v not in self.incompat[b]]
        self.add([-a-1,-b-1]+possible)

    def cut_cycle(self,cyc):
        # At least two vertices of the old forbidden cycle must be selected.
        for a in cyc:self.add(v+1 for v in cyc if a!=v)

    def sat(self,name):
        cnf=HERE/(name+'.cnf')
        with cnf.open('w')as out:
            print('p cnf',len(self.adj),len(self.clauses),file=out)
            for c in sorted(self.clauses):print(*c,0,file=out)
        proc=subprocess.run([str(CADICAL),'--quiet',str(cnf)],capture_output=True,text=True)
        if proc.returncode==20:return None
        assert proc.returncode==10,(proc.stdout,proc.stderr)
        return {int(w)-1 for l in proc.stdout.splitlines() if l.startswith('v ') for w in l.split()[1:] if int(w)>0}

def main(path):
    graph=graph6(path.read_text())
    M=Model(graph)
    name=path.stem+'-fold'
    n=len(graph)
    lengths=[1<<k for k in range(2,n.bit_length())]
    for d in lengths:
        cycles=list(find_cycles(graph,d,64))
        print('base',d,'cycles enumerated up to limit',len(cycles),flush=True)
        for c in cycles:M.cut_cycle(c)
        if cycles:break
    for iteration in range(500):
        S=M.sat(name)
        if S is None:
            print('UNSAT',name,iteration,len(M.clauses),flush=True)
            return
        g,around=fold(graph,S)
        assert min(len(row) for row in g if row)>=3
        before=len(M.clauses)
        for d in lengths:
            if d>n-len(S)+1:break
            added=0
            for c in find_cycles(g,d,64):
                added+=1
                if n not in c:M.cut_cycle(c);continue
                j=c.index(n)
                t=c[j+1:]+c[:j]
                a,b=around[t[0]],around[t[-1]]
                if a==b:M.cut_cycle((a,)+t)
                else:M.cut_path((a,)+t+(b,))
            if added:break
        print('round',iteration,'size',len(S),'dyadic length',d,'new clauses',len(M.clauses)-before,flush=True)
        if len(M.clauses)==before:
            if added==0:
                print('WIN',sorted(S),flush=True);return
            raise RuntimeError('no progress')

if __name__=='__main__':
    import sys
    main(Path(sys.argv[1]))
