"""Look for dense dyadic-free subdivisions of a small complete graph.

Edge lengths are integral between one and maxlen. An unary exact-count
prefix circuit enforces all forbidden cycle sums, plus total density.
"""
from itertools import combinations,permutations
import argparse
from pathlib import Path
import subprocess
from rung_paths import findcycle
import json


class Bound:
    def __init__(self):
        self.var=0
        self.cnf=[]

    def new(self):
        self.var+=1
        return self.var

    def forbid(self,vs,goals):
        goals=list(goals)
        if not goals:return
        limit=max(goals)
        states=[self.new()]
        self.cnf.append(states[:])
        for x in vs:
            new=[self.new() for _ in range(min(len(states)+1,limit+1))]
            for j,v in enumerate(states):
                self.cnf.append([-v,x,new[j]])
                if j+1<len(new):self.cnf.append([-v,-x,new[j+1]])
            states=new
        for g in goals:self.cnf.append([-states[g]])


def run(k,maxlen,waste,solver,stem,seconds):
    sr=Bound();edges=list(combinations(range(k),2))
    byedge={e:[sr.new() for _ in range(maxlen-1)] for e in edges}
    for vs in byedge.values():
        for a,b in zip(vs,vs[1:]):sr.cnf.append([a,-b])
    allowed=waste-3*k+2*len(edges)
    vs=sum(byedge.values(),[])
    if allowed<0:return dict(status='unattainable-density')
    sr.forbid(vs,range(allowed+1,len(vs)+1))
    for s in range(3,k+1):
        goals=[(1<<i)-s for i in range(2,(maxlen*s).bit_length()) if s<=1<<i<=maxlen*s]
        for nod in combinations(range(k),s):
            for rem in permutations(nod[1:]):
                if rem[0]>rem[-1]:continue
                ring=(nod[0],)+rem
                vs=sum((byedge[tuple(sorted((a,b)))] for a,b in zip(ring,ring[1:]+ring[:1])),[])
                sr.forbid(vs,goals)
    cnf=stem.with_suffix('.cnf');log=stem.with_suffix('.log')
    cnf.write_text(f'p cnf {sr.var} {len(sr.cnf)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in sr.cnf))
    with log.open('w') as f:
        try:ret=subprocess.run([str(solver),str(cnf),str(stem.with_suffix('.drat'))],stdout=f,timeout=seconds).returncode
        except subprocess.TimeoutExpired:return dict(status='UNKNOWN-TIME')
    if ret==20:return dict(status='solver-unsat')
    assert ret==10
    values={int(v) for line in log.read_text().splitlines() if line.startswith('v ') for v in line[2:].split()}
    g=[0]*k; lens=[]
    for (a,b),vs in byedge.items():
        length=1+sum(x in values for x in vs);lens.append(length)
        chain=[a]+list(range(len(g),len(g)+length-1))+[b]
        g.extend([0]*(length-1))
        for x,y in zip(chain,chain[1:]):g[x]|=1<<y;g[y]|=1<<x
    assert all(findcycle(g,1<<i) is None for i in range(2,len(g).bit_length()))
    d=3*len(g)-sum(row.bit_count() for row in g)
    assert d<=waste
    return dict(status='verified-witness',k=k,lengths=lens,order=len(g),deficit=d,adj=g)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('k',type=int);ap.add_argument('maxlen',type=int);ap.add_argument('waste',type=int)
    ap.add_argument('solver',type=Path);ap.add_argument('stem',type=Path);ap.add_argument('--seconds',type=int,default=90)
    args=ap.parse_args();out=run(args.k,args.maxlen,args.waste,args.solver,args.stem,args.seconds)
    args.stem.with_suffix('.json').write_text(json.dumps(out,indent=2));print(out)
