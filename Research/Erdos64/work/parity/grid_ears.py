"""Search a K_{a,b} grid for a port cover by disjoint-interior external
two-edge paths and/or internal added edges. Ports can have arbitrary
added degree. A satisfying assignment to pair constraints is refined on
actual short cycles, while a time-limited solve is recorded unknown.
"""
import argparse
import json
from pathlib import Path
from itertools import combinations
from functools import lru_cache
import subprocess
from time import monotonic
from grid_edges import grid,norm,color
from grid_completion import path
from balanced_k4 import cycles


def add(g,u,v,d):
    if d==1:g[u]|=1<<v;g[v]|=1<<u
    else:
        w=len(g);g.append((1<<u)|(1<<v));g[u]|=1<<w;g[v]|=1<<w


def run(a,b,stem,solver,mode,seconds):
    assert min(a,b)>=4
    start=monotonic();deadline=start+seconds
    ref,small=grid(4,4);to_id={d:i for i,d in enumerate(small)};ps=(4,8,16)
    @lru_cache(None)
    def bad(key,ds):
        ids=[to_id[t] for t in key];g=ref
        if len(ds)==1:
            if ((color(key[0])==color(key[1]))==(ds[0]==1)):return False
        else:
            g=ref[:];add(g,*ids[:2],ds[0])
        s,t=ids[-2:];d=ds[-1]
        return any(path(g,s,t,p-d) is not None for p in ps)
    graph,labels=grid(a,b);ne=[]
    for i,j in combinations(range(len(labels)),2):
        if labels[j][0]<2:continue
        key=norm((labels[i],labels[j]))
        if mode=='mixed' and not graph[i]>>j&1 and not bad(key,(1,)):ne.append((i,j,1))
        if labels[i][0]>=2 and not bad(key,(2,)):ne.append((i,j,2))
    initial=[]
    for i,label in enumerate(labels):
        if label[0]>=2:initial.append(' '.join(str(j+1) for j,(u,v,_) in enumerate(ne) if i in (u,v))+' 0\n')
    for k,(u,v,d) in enumerate(ne):
        for l in range(k):
            s,t,dd=ne[l]
            if bad(norm((labels[u],labels[v],labels[s],labels[t])),(d,dd)):
                initial.append(f'-{k+1} -{l+1} 0\n')
    cnf=stem.with_suffix('.cnf');proof=stem.with_suffix('.lrat');log=stem.with_suffix('.log')
    extras=[];seen=set();rounds=0
    while monotonic()<deadline:
        cnf.write_text(f'p cnf {len(ne)} {len(initial)+len(extras)}\n'+''.join(initial)+''.join(extras))
        with log.open('w') as f:
            try:ret=subprocess.run([str(solver),'--lrat','--no-binary',str(cnf),str(proof)],stdout=f,timeout=max(1,deadline-monotonic())).returncode
            except subprocess.TimeoutExpired:break
        if ret==20:return dict(status='solver-unsat',clauses=len(initial),orbit_checks=bad.cache_info().currsize,rounds=rounds,extras=len(extras))
        if ret!=10:raise RuntimeError(ret)
        assigned={int(x) for line in log.read_text().splitlines() if line.startswith('v ') for x in line[2:].split()}
        h=graph[:];edge_var={};demands=[]
        for i,(u,v,d) in enumerate(ne,1):
            if i not in assigned:continue
            if d==1:edge_var[tuple(sorted((u,v)))]=i
            else:edge_var[u,len(h)]=i;edge_var[v,len(h)]=i
            add(h,u,v,d);demands.append((u,v,d))
        counter=0
        try:
            for p in (4,8,16,32,64,128):
                if p>len(h):break
                for cy in cycles(h,p,deadline):
                    variables=frozenset(edge_var[e] for u,v in zip(cy,cy[1:]+cy[:1]) if (e:=tuple(sorted((u,v)))) in edge_var)
                    assert variables
                    if variables in seen:continue
                    seen.add(variables);extras.append(' '.join(str(-x) for x in sorted(variables))+' 0\n');counter+=1
                    if counter>=100:break
                if counter:break
        except TimeoutError:break
        if not counter:return dict(status='dyadic-free-covered-core',required=len(graph),order=len(h),added=demands,adj=h,rounds=rounds)
        rounds+=1
    return dict(status='unknown-time',rounds=rounds,extras=len(extras),clauses=len(initial))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('a',type=int);ap.add_argument('b',type=int)
    ap.add_argument('mode',choices=['ears','mixed']);ap.add_argument('stem',type=Path);ap.add_argument('solver',type=Path)
    ap.add_argument('--seconds',type=int,default=120);args=ap.parse_args()
    ans=run(args.a,args.b,args.stem,args.solver,args.mode,args.seconds)
    args.stem.with_suffix('.json').write_text(json.dumps(ans));print({k:v for k,v in ans.items() if k not in ['adj','added']})
