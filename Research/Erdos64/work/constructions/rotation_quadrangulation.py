"""Find a closed quadrangulation on a simple 5-regular graph with an odd number of faces.

Every edge lies in two selected squares.  Every pair of incident edges is
used together at most once: the resulting link at a vertex is a simple
2-regular graph on five vertices, necessarily a 5-cycle.
"""
from itertools import combinations
from collections import defaultdict,Counter
from rotation_incremental import Solver,HERE,code_graph
import subprocess,json


def try_graph(g):
    n=len(g);squares=[]
    for a in range(n):
        for b,d in combinations(sorted(v for v in g[a]if v>a),2):
            for c in (g[b]&g[d]):
                if c>a:squares.append((a,b,c,d))
    edge_rows=defaultdict(list);links=defaultdict(list)
    for i,c in enumerate(squares,1):
        for j,v in enumerate(c):
            a,b=c[j-1],c[(j+1)%4]
            edge_rows[tuple(sorted((v,b)))].append(i)
            links[v,tuple(sorted((a,b)))].append(i)
    edges=[(u,v)for u,row in enumerate(g)for v in row if u<v]
    if any(len(edge_rows[e])<2 for e in edges):return
    proof=Solver(name='cadical195')
    for e in edges:
        sets=edge_rows[e]
        for idx in range(len(sets)):proof.add_clause(sets[:idx]+sets[idx+1:])
        for three in combinations(sets,3):proof.add_clause([-v for v in three])
    for sets in links.values():
        for a,b in combinations(sets,2):proof.add_clause([-a,-b])
    if not proof.solve():proof.delete();return
    model=set(proof.get_model());proof.delete()
    fs=[c for j,c in enumerate(squares,1)if j in model];orders=[]
    for v in range(n):
        adj={u:[]for u in g[v]}
        for c in fs:
            if v not in c:continue
            i=c.index(v);a,b=c[i-1],c[(i+1)%4];adj[a].append(b);adj[b].append(a)
        assert all(len(set(row))==2 for row in adj.values())
        a=min(adj);p=[a,min(adj[a])]
        while len(p)<5:p.append(next(u for u in adj[p[-1]]if u!=p[-2]))
        assert len(set(p))==5 and a in adj[p[-1]]
        orders.append(p)
    assert len(fs)%2==1
    return orders,fs


def main():
    command='cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd5D5 12'
    out=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',command],capture_output=True,text=True,check=True).stdout
    for i,code in enumerate(out.splitlines()):
        hit=try_graph(code_graph(code))
        if hit:
            order,fs=hit
            file=HERE/'quadrangulation_12.json';file.write_text(json.dumps(dict(code=code,orders=order,faces=fs)))
            print('QUADRANGULATION',i,code,'faces',len(fs),flush=True);return
    print('NONE',flush=True)


if __name__=='__main__':main()
