"""Adversarial completion of the 12 conditioned, parity-repaired crossing substrates.

For a fixed maximum cut, its omitted edges are a same-color perfect matching
on degree-two sites. Precompute every pair-only dyadic exactly via the binary
cycle space. Search for a triangle/square-free completion; optionally forbid
ALL dyadics using exactly two matching edges. Separate maximum-cut inequalities
by a full optimum solve, stopping at 100 rejected matchings per instance.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from parity_escape import HERE,E,chords
from weighted_series import dyadic
from crossing_kernel import maximum
from pysat.card import CardEnc
from pysat.solvers import Solver


def instance(state):
    w=state['weights'];mask=state['voltage'];t_edges=[];n=12
    for j,(u,v) in enumerate(E):
        toggle=int(j in chords and (mask>>chords.index(j))&1)
        for s in range(2):
            a=2*u+s;b=2*v+(s^toggle)
            route=[a,*range(n,n+w[j]-1),b];n+=w[j]-1
            t_edges.extend(zip(route,route[1:]))
    adj=[set() for _ in range(n)]
    for a,b in t_edges:adj[a].add(b);adj[b].add(a)
    c={0:0};par={0:None};path={0:0};queue=[0];T=set();eid={frozenset(e):i for i,e in enumerate(t_edges)}
    for v in queue:
        for u in sorted(adj[v]):
            if u in c: assert c[u]!=c[v];continue
            c[u]=c[v]^1;par[u]=v;queue.append(u);i=eid[frozenset((v,u))];T.add(i);path[u]=path[v]^(1<<i)
    assert len(c)==n
    space=[0]
    for i,(a,b) in enumerate(t_edges):
        if i not in T:
            basis=path[a]^path[b]^(1<<i);space+= [z^basis for z in space]
    candidates=[(a,b) for a,b in combinations(range(12,n),2) if c[a]==c[b] and not (adj[a]&adj[b])]
    return n,t_edges,adj,c,path,space,candidates


def eligible_pair(e,f,edges,cosets,path):
    a,b=e;u,v=f
    base=path[a]^path[b]^path[u]^path[v]
    outputs=set()
    for z in cosets:
        mask=base^z;length=mask.bit_count()+2
        if not dyadic(length) or length in outputs:continue
        g={}
        def add(i,j):g.setdefault(i,[]).append(j);g.setdefault(j,[]).append(i)
        add(a,b);add(u,v)
        while mask:
            bit=mask&-mask;add(*edges[bit.bit_length()-1]);mask-=bit
        if not all(len(r)==2 for r in g.values()):continue
        seen={a};todo=[a]
        while todo:
            for j in g[todo.pop()]:
                if j not in seen:seen.add(j);todo.append(j)
        if len(seen)==len(g):outputs.add(length)
    return outputs


def run(state,strict):
    n,edges,adj,c,path,space,candidates=instance(state);F=[];top=len(candidates)
    for u in range(12,n):
        ids=[i+1 for i,e in enumerate(candidates) if u in e];F.append(ids)
        F.extend((-i,-j) for i,j in combinations(ids,2))
    for (i,e),(j,f) in combinations(enumerate(candidates),2):
        if set(e)&set(f):continue
        if (f[0] in adj[e[0]] and f[1] in adj[e[1]]) or (f[1] in adj[e[0]] and f[0] in adj[e[1]]):
            F.append((-i-1,-j-1));continue
        if strict and eligible_pair(e,f,edges,space,path):F.append((-i-1,-j-1))
    examined=0;cuts=[]
    with Solver(name='cadical195',bootstrap_with=F) as solver:
        while solver.solve():
            chosen=set(solver.get_model());M=[e for i,e in enumerate(candidates,1) if i in chosen];G=[r.copy() for r in adj]
            for u,v in M:G[u].add(v);G[v].add(u)
            assert len(M)*2==n-12 and all(len(r)==3 for r in G)
            other,opt,_=maximum(G);examined+=1
            if opt==len(M):
                return 'witness',examined,{'source':state,'crossing':edges,'matching':M,'cut':[c[i] for i in range(n)],'strict':strict},cuts
            Z={v for v in range(n) if bool(c[v])!=other[v]};boundary=sum((u in Z)!=(v in Z) for u,v in edges)
            ii=[i for i,(u,v) in enumerate(candidates,1) if (u in Z)!=(v in Z)]
            assert sum((u in Z)!=(v in Z) for u,v in M)>boundary
            cuts.append(sorted(Z))
            bound=CardEnc.atmost(ii,bound=boundary,top_id=top);top=max(top,bound.nv)
            for clause in bound.clauses:solver.add_clause(clause)
            if examined==100:return 'cap',examined,None,cuts
    return 'exhausted',examined,None,cuts


if __name__=='__main__':
    states=json.loads((HERE/'parity_escape_result.json').read_text())['survivors'];report={}
    for strict in (True,False):
        out=[]
        for state in states:
            status,k,w,cuts=run(state,strict);out.append([status,k,w,cuts])
            if w:break
        print('forbid two-edge dyadics',strict,Counter(q[0] for q in out),'matchings separated/tested',sum(q[1] for q in out),flush=True)
        report[str(strict)]=out
    (HERE/'conditioned_match_result.json').write_text(json.dumps(report,indent=1)+'\n')
