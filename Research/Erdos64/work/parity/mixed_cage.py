"""Fit H7/H15 ports on an explicit cubic base to raise the shortest crossing cycle."""
import argparse,json
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[1]/'structural/deps'))
import z3
from pole_covers import graph6,LIB,bits
from quotient_network import path_list


def rings(q,cap):
    def walk(p):
        if p[0] in q[p[-1]] and len(p)>=3 and p[1]<p[-1]:yield tuple(p)
        if len(p)==cap:return
        for v in q[p[-1]]:
            if v>p[0] and v not in p:yield from walk(p+[v])
    for v in range(len(q)):yield from walk([v])


def save(q,types,special,out):
    g=[];ports=[]
    for i,t in enumerate(types):
        module=graph6(LIB['H15' if t else 'A7']);ps=[j for j,u in enumerate(module) if u.bit_count()==2]
        small=5 if t else 3
        a,b=next((a,b) for a,b in combinations(ps,2) if min(map(len,path_list(module,set(range(len(module))),a,b)))==small+1)
        c=next(iter(set(ps)-{a,b}));rem=sorted(set(q[i])-{special[i]})
        assignment={special[i]:c,rem[0]:a,rem[1]:b};ports.append({j:len(g)+v for j,v in assignment.items()})
        offset=len(g);g.extend([{offset+j for j in bits(row)} for row in module])
    for v in range(len(q)):
        for u in q[v]:
            if u<v:continue
            x,y=ports[v][u],ports[u][v];g[x].add(y);g[y].add(x)
    assert all(len(row)==3 and i not in row and all(i in g[j] for j in row) for i,row in enumerate(g))
    data=dict(order=len(g),quotient=q,types=types,special=special,adj=[sorted(r) for r in g])
    out.write_text(json.dumps(data));print('verified degree/order; order',len(g),flush=True)


def solve(q,path,budget,timeout):
    n=len(q);s=z3.Solver();s.set(timeout=timeout)
    T=[z3.Bool(f't{i}') for i in range(n)]
    B=[{u:z3.Bool(f'b{i}_{u}') for u in row} for i,row in enumerate(q)]
    for row in B:s.add(z3.PbEq([(v,1) for v in row.values()],1))
    cycles=list(rings(q,10))
    for p in cycles:
        terms=[]
        for j,v in enumerate(p):
            missing=next(w for w in q[v] if w not in (p[j-1],p[(j+1)%len(p)]))
            b=B[v][missing];terms.extend(((T[v],1),(b,1),(z3.And(b,T[v]),1)))
        s.add(z3.PbGe(terms,33-3*len(p)))
    print('base',n,'cycles to check',len(cycles),flush=True)
    while budget>=0:
        s.push();s.add(z3.PbLe([(t,1) for t in T],budget))
        res=s.check();print('bound',budget,str(res),flush=True)
        if res!=z3.sat:break
        model=s.model();typ=[int(z3.is_true(model[v])) for v in T]
        sp=[next(u for u,a in row.items() if z3.is_true(model[a])) for row in B]
        save(q,typ,sp,path.with_name(path.stem+'_'+str(sum(typ))+'.json'))
        s.pop();budget=sum(typ)-1


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('base',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--budget',type=int,default=27);ap.add_argument('--timeout',type=int,default=45000)
    a=ap.parse_args();q=json.loads(a.base.read_text())['quotient'];solve(q,a.out,a.budget,a.timeout)
