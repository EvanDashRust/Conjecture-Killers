"""Can edges on the existing vertices repair a uniformly 3-subdivided
K_{a,b}? Use all degree-raising edges (overlap allowed). A finite orbit
table of single and paired additions forbids C4/C8/C16; optional 32.
This is a necessary screen. A surviving assignment is not a solution.
"""
import argparse
import json
from pathlib import Path
from itertools import combinations
from functools import lru_cache
import subprocess
from augment_subdivisions import seed
from grid_completion import path


def norm(items):
    rows={};cols={};result=[]
    for t,i,j in items:
        if i>=0 and i not in rows:rows[i]=len(rows)
        if j>=0 and j not in cols:cols[j]=len(cols)
        result.append((t,rows.get(i,-1),cols.get(j,-1)))
    return tuple(result)


def grid(a,b):
    edges=[(i,a+j) for i in range(a) for j in range(b)]
    labels=[(0,i,-1) for i in range(a)]+[(1,-1,j) for j in range(b)]
    for i in range(a):
        for j in range(b):labels.extend([(2,i,j),(3,i,j)])
    return seed(a+b,edges,3),labels


def color(p):return (0,1,1,0)[p[0]]


def run(a,b,cut,stem,solver):
    ref,small=grid(4,4);key_to_id={d:i for i,d in enumerate(small)}
    ps=tuple(p for p in (4,8,16,32) if p<=cut)
    @lru_cache(None)
    def bad(key):
        points=[key_to_id[t] for t in key];g=ref
        if len(points)==2:
            if color(key[0])==color(key[1]):return False
        else:
            u,v=points[:2];g=ref[:];g[u]|=1<<v;g[v]|=1<<u
        s,t=points[-2:]
        return any(path(g,s,t,p-1) is not None for p in ps)
    graph,labels=grid(a,b);ne=[]
    for i,j in combinations(range(len(labels)),2):
        if labels[j][0]<2 or graph[i]>>j&1:continue
        if not bad(norm((labels[i],labels[j]))):ne.append((i,j))
    cnf=stem.with_suffix('.cnf');proof=stem.with_suffix('.lrat')
    chunks=[]
    for i,label in enumerate(labels):
        if label[0]>=2:chunks.append(' '.join(str(j+1) for j,e in enumerate(ne) if i in e)+' 0\n')
    for k,(u,v) in enumerate(ne):
        for l in range(k):
            s,t=ne[l]
            if bad(norm((labels[u],labels[v],labels[s],labels[t]))):chunks.append(f'-{k+1} -{l+1} 0\n')
    cnf.write_text(f'p cnf {len(ne)} {len(chunks)}\n'+''.join(chunks))
    log=stem.with_suffix('.log')
    with log.open('w') as f:
        ret=subprocess.run([str(solver),'--lrat','--no-binary',str(cnf),str(proof)],stdout=f,timeout=180).returncode
    result=dict(a=a,b=b,cut=cut,variables=len(ne),clauses=len(chunks),orbits=bad.cache_info().currsize)
    if ret==20:result['status']='UNSAT-solver'
    elif ret==10:
        assigned={int(x) for line in log.read_text().splitlines() if line.startswith('v ') for x in line[2:].split()}
        result.update(status='pair-screen-passed',added=[e for i,e in enumerate(ne,1) if i in assigned])
    else:raise RuntimeError(ret)
    stem.with_suffix('.json').write_text(json.dumps(result));print({k:v for k,v in result.items() if k!='added'})


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('a',type=int);ap.add_argument('b',type=int)
    ap.add_argument('cut',type=int);ap.add_argument('stem',type=Path);ap.add_argument('solver',type=Path)
    args=ap.parse_args();run(args.a,args.b,args.cut,args.stem,args.solver)
