"""Can a matching contraction preserve the targeted cycle exclusions?

Only triangle-free edges are contractible, so in a C4-free input the
result has no parallel edges or degree loss. A source cycle survives
as a simple cycle precisely when it has no matched chord; its new length
is the old length minus the matched perimeter edges. Each lazy clause
is checked against an explicit source cycle.
"""
from itertools import combinations
from pathlib import Path
from time import monotonic
import argparse
import json
import subprocess
from parity_search import graph6,bits
from balanced_k4 import cycles


def edge(a,b):return tuple(sorted((a,b)))


class Search:
    def __init__(self,adj):
        self.adj=adj
        self.edges={edge(a,b):0 for a,row in enumerate(adj) for b in bits(row)
                    if a<b and not (row&adj[b])}
        self.var=0
        self.clauses=[]
        self.cycles=set()
        for e in self.edges:
            self.edges[e]=self.new()
        for v,row in enumerate(adj):
            vs=[self.edges[edge(v,b)] for b in bits(row) if edge(v,b) in self.edges]
            self.clauses.extend([[-x,-y] for x,y in combinations(vs,2)])
        self.clauses.append(list(self.edges.values()))

    def new(self):
        self.var+=1
        return self.var

    def add_cycle(self,ring,target):
        perimeter=frozenset(edge(a,b) for a,b in zip(ring,ring[1:]+ring[:1]))
        key=perimeter,target
        if key in self.cycles:return False
        self.cycles.add(key)
        target_count=len(ring)-target
        if not 0<=target_count<=len(ring)//2:return False
        vs=[self.edges[e] for e in sorted(perimeter) if e in self.edges]
        if len(vs)<target_count:return False
        nodes=set(ring)
        extra=[x for (a,b),x in self.edges.items() if a in nodes and b in nodes and (a,b) not in perimeter]
        if target_count==0:
            self.clauses.append([*extra,*vs])
        elif target_count<=2:
            for picked in combinations(vs,target_count):
                self.clauses.append(extra+[-x if x in picked else x for x in vs])
        else:
            # states[k] means exactly k selected up to current prefix.
            # Forbidding the correct final state only needs forward implication.
            states=[self.new()]
            self.clauses.append([states[0]])
            for x in vs:
                nexts=[self.new() for _ in range(min(len(states)+1,target_count+1))]
                for j,prev in enumerate(states):
                    self.clauses.append([-prev,x,nexts[j]])
                    if j+1<len(nexts):
                        self.clauses.append([-prev,-x,nexts[j+1]])
                states=nexts
            self.clauses.append(extra+[-states[target_count]])
        return True

    def quotient(self,match):
        n=len(self.adj)
        rep=list(range(n))
        for a,b in match:
            rep[b]=a
        ids={v:i for i,v in enumerate(sorted(set(rep)))}
        q=[0]*len(ids)
        lifts={}
        for v,row in enumerate(self.adj):
            for w in bits(row):
                if w<=v:continue
                a,b=ids[rep[v]],ids[rep[w]]
                if a==b:continue
                assert (a,b) not in lifts
                lifts[a,b]=v,w
                lifts[b,a]=w,v
                q[a]|=1<<b
                q[b]|=1<<a
        assert min(x.bit_count() for x in q)>=3
        return q,lifts

    def source_cycle(self,cy,lifts,match):
        path=[]
        for j,v in enumerate(cy):
            entry=lifts[cy[j-1],v][1]
            out=lifts[v,cy[(j+1)%len(cy)]][0]
            path.append(entry)
            if entry!=out:
                assert edge(entry,out) in match
                path.append(out)
        assert len(set(path))==len(path)
        assert all(self.adj[a]>>b&1 for a,b in zip(path,path[1:]+path[:1]))
        return path


def run(adj,targets,solver,stem,seconds):
    deadline=monotonic()+seconds
    sr=Search(adj)
    cnf,log,proof=[stem.with_suffix(x) for x in (".cnf",".log",".lrat")]
    for t in targets:
        for n in (t,t+1):
            if n>10:continue
            for ring in cycles(adj,n,deadline):
                sr.add_cycle(ring,t)
    iteration=0
    while monotonic()<deadline:
        cnf.write_text(f"p cnf {sr.var} {len(sr.clauses)}\n"+"".join(
            " ".join(map(str,c))+" 0\n" for c in sr.clauses))
        with log.open("w") as f:
            p=subprocess.run([str(solver),"--lrat","--no-binary",str(cnf),str(proof)],
                             stdout=f,stderr=subprocess.STDOUT,timeout=max(1,deadline-monotonic()))
        if p.returncode==20:
            return dict(status="UNSAT-SOLVER",iterations=iteration,source_cycles=len(sr.cycles))
        if p.returncode!=10:raise RuntimeError(p.returncode)
        values={int(x) for line in log.read_text().splitlines() if line.startswith("v ") for x in line[2:].split()}
        match={e for e,v in sr.edges.items() if v in values}
        q,lifts=sr.quotient(match)
        bad=0
        for t in targets:
            if t>len(q):continue
            for cy in cycles(q,t,deadline):
                assert sr.add_cycle(sr.source_cycle(cy,lifts,match),t)
                bad+=1
                if bad==100:break
            if bad:break
        if not bad:
            return dict(status="WITNESS",order=len(q),matching=sorted(match),
                        adjacency=[list(bits(a)) for a in q],targets=targets,iterations=iteration)
        iteration+=1
    return dict(status="UNKNOWN-TIME")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("graph",type=Path)
    ap.add_argument("--targets",nargs="+",type=int,required=True)
    ap.add_argument("--cadical",type=Path,required=True)
    ap.add_argument("--prefix",type=Path,required=True)
    ap.add_argument("--seconds",type=int,default=90)
    args=ap.parse_args()
    try:result=run(graph6(args.graph.read_text()),args.targets,args.cadical,args.prefix,args.seconds)
    except (TimeoutError,subprocess.TimeoutExpired):result=dict(status="UNKNOWN-TIME")
    args.prefix.with_suffix(".json").write_text(json.dumps(result,indent=2))
    print({k:v for k,v in result.items() if k!="adjacency"})
