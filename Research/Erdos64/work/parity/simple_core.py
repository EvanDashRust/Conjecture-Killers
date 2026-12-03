"""Find simple uniform near-cubic cores by eliminating short quotient cycles.

Every learned clause has a local certificate: it forbids retaining the
edge paths for a loop or for a pair of parallel quotient edges, with exactly
the indicated branch / nonbranch roles. A SAT answer is a list of actual
paths in the input graph, verified separately. Unknown on timeout.
"""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import argparse
import json
import subprocess
import time
from uniform_core import problem, recover, verify
from parity_search import graph6


def bad_paths(paths):
    pairs = defaultdict(list)
    for path in paths:
        a,b = path[0],path[-1]
        if a == b:
            yield [path]
        else:
            pairs[tuple(sorted((a,b)))].append(path)
    for parallel in pairs.values():
        yield from combinations(parallel,2)


def blocking(paths, role, edges):
    endpoints = {v for p in paths for v in (p[0],p[-1])}
    internal = {v for p in paths for v in p[1:-1]}
    edge_set = {tuple(sorted((a,b))) for p in paths for a,b in zip(p,p[1:])}
    return ([-edges[k] for k in sorted(edge_set)] +
            [-role[v][0] for v in sorted(endpoints)] +
            [role[v][0] for v in sorted(internal)])


def at_least_four(n,clauses,variables):
    # p[i,j] implies at least j positives in the first i inputs.
    previous=[]
    for v in variables:
        current=[]
        for j in range(1,min(4,len(previous)+1)+1):
            n+=1
            pn=n
            current.append(pn)
            pred=previous[j-1:j]
            clauses.append([-pn,*pred,v])
            if j>1:
                clauses.append([-pn,*pred,previous[j-2]])
        previous=current
    clauses.append(previous[3:4])
    return n


def solve(adj,length,cadical,prefix,seconds):
    if 6*length-2>len(adj):
        return dict(result="excluded by vertex count")
    n,clauses,roles,edges=problem(adj,length)
    n=at_least_four(n,clauses,[r[0] for r in roles])
    base=len(clauses)
    witnesses=[]
    start=time.monotonic()
    cnf=prefix.with_suffix(".cnf")
    proof=prefix.with_suffix(".lrat")
    log=prefix.with_suffix(".log")
    while True:
        remaining=seconds-(time.monotonic()-start)
        if remaining<=0:
            result=dict(result="UNKNOWN")
            break
        cnf.write_text(f"p cnf {n} {len(clauses)}\n"+"".join(
            " ".join(map(str,c))+" 0\n" for c in clauses))
        with log.open("w") as f:
            try:
                p=subprocess.run([str(cadical),"--lrat","--no-binary",str(cnf),str(proof)],
                    stdout=f,stderr=subprocess.STDOUT,timeout=remaining)
            except subprocess.TimeoutExpired:
                result=dict(result="UNKNOWN")
                break
        if p.returncode==20:
            result=dict(result="UNSAT-SOLVER")
            break
        if p.returncode!=10:
            raise RuntimeError(f"solver returned {p.returncode}")
        values={int(k) for line in log.read_text().splitlines()
                if line.startswith("v ") for k in line[2:].split()}
        model=recover(adj,length,roles,edges,values)
        bad=list(bad_paths(model['paths']))
        if not bad:
            verify(adj,length,model['branch'],model['paths'])
            result=dict(result="SAT",**model)
            break
        for paths in bad:
            clauses.append(blocking(paths,roles,edges))
            witnesses.append(paths)
    result.update(length=length,order=len(adj),base_clauses=base,
                  blocked_obstructions=witnesses,seconds=round(time.monotonic()-start,3))
    prefix.with_suffix(".json").write_text(json.dumps(result,indent=2))
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("graph",type=Path)
    parser.add_argument("length",type=int)
    parser.add_argument("--cadical",type=Path,required=True)
    parser.add_argument("--prefix",type=Path,required=True)
    parser.add_argument("--seconds",type=int,default=60)
    args=parser.parse_args()
    result=solve(graph6(args.graph.read_text()),args.length,args.cadical,args.prefix,args.seconds)
    print({k:v for k,v in result.items() if k not in ("paths","blocked_obstructions")})
