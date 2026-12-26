"""Exact feasibility of simple-cycle counts balanced locally by mixtures of triple turns."""
from itertools import combinations, product
from argparse import ArgumentParser
import z3

def rows(n, edges):
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    turns = {(v,a,b) for v in range(n) for a,b in combinations(sorted(adj[v]),2)}
    def key(v,a,b):
        return v,min(a,b),max(a,b)
    cycles=[]
    for s in range(n):
        def walk(v,path):
            if len(path)>=3 and s in adj[v] and path[1]<v:
                cycles.append(tuple(key(x,path[j-1],path[(j+1)%len(path)]) for j,x in enumerate(path)))
            for w in adj[v]:
                if w>s and w not in path:walk(w,path+[w])
        walk(s,[s])
    triples=[(key(v,a,b),key(v,a,c),key(v,b,c)) for v in range(n) for a,b,c in combinations(sorted(adj[v]),3)]
    return turns,cycles,triples

def check(n,edges):
    turns,cycles,triples=rows(n,edges)
    # Strict separating dual: negative on every cycle, nonnegative on every triple.
    var={x:z3.Real("x_%s_%s_%s"%x) for x in turns}
    solver=z3.Solver()
    solver.add([sum(var[x] for x in c)<=-1 for c in cycles])
    solver.add([sum(var[x] for x in t)>=0 for t in triples])
    if solver.check()==z3.sat:
        m=solver.model()
        return {str(x):str(m.eval(y,model_completion=True)) for x,y in sorted(var.items())}
    return None

def six(line):
    n=ord(line[0])-63
    bits=''.join(format(ord(s)-63,'06b') for s in line[1:])
    return n,[(u,v) for i,(v,u) in enumerate((v,u) for v in range(n) for u in range(v)) if bits[i]=='1']

def main():
    p=ArgumentParser()
    p.add_argument("graph6",nargs="?")
    opts=p.parse_args()
    if opts.graph6:
        with open(opts.graph6) as f:
            for i,line in enumerate(f):
                n,e=six(line.strip())
                out=check(n,e)
                if out is not None:
                    print("separating example",i,n,e,out,flush=True)
                    return
            print("completed",i+1)
        return
    for n in range(4,11):
        rim=[(v+1,(v+1)%(n-1)+1) for v in range(n-1)]
        edges=rim+[(0,v) for v in range(1,n)]
        print("wheel",n,check(n,edges),flush=True)
if __name__=="__main__":main()
