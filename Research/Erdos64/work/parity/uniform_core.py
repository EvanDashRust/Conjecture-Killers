"""Find a uniform even subdivision of a cubic or singly deficient cubic core.

The internal role is distance to the nearest branch along the chosen core
edge, so roles on a length-2d path read 0,1,...,d,...,1,0. SAT has no
connectivity requirement. Every active component contains a branch.
"""
from itertools import combinations
from pathlib import Path
import argparse
import json
import subprocess
from parity_search import bits, check_graph, graph6


def problem(adj, length):
    check_graph(adj)
    assert length >= 2 and length % 2 == 0
    d = length//2
    n = len(adj)
    var=0
    def new():
        nonlocal var
        var+=1
        return var
    role = [[new() for _ in range(d+1)] for _ in range(n)]
    missing = [new() for _ in range(n)]
    edges={(v,w):new() for v,vs in enumerate(adj) for w in bits(vs) if v<w}
    clauses=[]
    for x,y in combinations(missing,2):
        clauses.append([-x,-y])
    clauses.append([r[0] for r in role])
    for v,rs in enumerate(role):
        ns=list(bits(adj[v]))
        es=[edges[min(v,w),max(v,w)] for w in ns]
        for a,b in combinations(rs,2):
            clauses.append([-a,-b])
        clauses.append([-missing[v],rs[0]])
        for i,(w,e) in enumerate(zip(ns,es)):
            clauses.append([-e,*rs])
            clauses.append([-rs[0],missing[v],e])
            for level,r in enumerate(rs):
                possible=[role[w][t] for t in (level-1,level+1) if 0<=t<=d]
                clauses.append([-e,-r,*possible])
        # All occupied vertices use at least two incident edges.
        for r in rs:
            for e,f in combinations(es,2):
                clauses.append([-r,e,f])
        # Nonbranches and the one optional deficient branch have degree two.
        for r in [*rs[1:],missing[v]]:
            clauses.append([-r,*[-e for e in es]])
        for level in range(1,d):
            for i,j in combinations(range(3),2):
                for q in (level-1,level+1):
                    clauses.append([-rs[level],-es[i],-es[j],-role[ns[i]][q],-role[ns[j]][q]])
    return var,clauses,role,edges


def verify(adj, length, branch, paths):
    """Independent verification from the explicit list of paths alone."""
    assert branch and len(set(branch))==len(branch)
    seen=set(branch)
    degree=dict.fromkeys(branch,0)
    for path in paths:
        assert len(path)==length+1
        assert path[0] in degree and path[-1] in degree
        for a,b in zip(path,path[1:]):
            assert adj[a] >> b & 1
        for v in path[1:-1]:
            assert v not in seen
            seen.add(v)
        degree[path[0]]+=1
        degree[path[-1]]+=1
    assert list(degree.values()).count(2)<=1 and all(k in (2,3) for k in degree.values())


def recover(adj,length,roles,edges,values):
    branch=[i for i,rs in enumerate(roles) if rs[0] in values]
    used=[set() for _ in adj]
    for (v,w),e in edges.items():
        if e in values:
            used[v].add(w)
            used[w].add(v)
    paths=[]
    for b in branch:
        for v in sorted(used[b]):
            path=[b,v]
            while path[-1] not in branch:
                nexts=used[path[-1]]-{path[-2]}
                assert len(nexts)==1 and len(path)<=length
                path.append(next(iter(nexts)))
            if tuple(path)<tuple(reversed(path)):
                paths.append(path)
    verify(adj,length,branch,paths)
    return dict(branch=branch,paths=paths)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("graph",type=Path)
    parser.add_argument("length",type=int)
    parser.add_argument("--seconds",type=int,default=60)
    parser.add_argument("--cadical",type=Path,required=True)
    parser.add_argument("--prefix",type=Path,required=True)
    args=parser.parse_args()
    adj=graph6(args.graph.read_text())
    n,clauses,role,edges=problem(adj,args.length)
    cnf=args.prefix.with_suffix(".cnf")
    cnf.write_text(f"p cnf {n} {len(clauses)}\n"+"".join(" ".join(map(str,c))+" 0\n" for c in clauses))
    log=args.prefix.with_suffix(".log")
    proof=args.prefix.with_suffix(".lrat")
    with log.open("w") as f:
        try:
            result=subprocess.run([str(args.cadical),"--lrat","--no-binary",
                                   str(cnf),str(proof)],stdout=f,stderr=subprocess.STDOUT,
                                  timeout=args.seconds)
            status=result.returncode
        except subprocess.TimeoutExpired:
            status="timeout"
    report=dict(source=args.graph.name,subdivision_length=args.length,solver_return=status)
    if status==10:
        vals={int(k) for line in log.read_text().splitlines() if line.startswith("v ") for k in line[2:].split()}
        report.update(result="SAT",**recover(adj,args.length,role,edges,vals))
    elif status==20:
        report.update(result="UNSAT-SOLVER",proof_bytes=proof.stat().st_size)
    else:
        report["result"]="UNKNOWN"
    args.prefix.with_suffix(".json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report))
