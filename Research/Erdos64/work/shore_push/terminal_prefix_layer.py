"""Optimistic finite prefix of two arcs of a shortest nonadjacent-terminal cycle."""
import argparse
import itertools
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'constructions'/'rotation_deps'))
from pysat.solvers import Solver


def modules(w):
    out=[]
    for x,y in itertools.product(range(1,w+1),repeat=2):
        out.append(('edge',(x,),(y,)))
        for a,b in ((1,1),(1,2),(2,1),(2,2)):
            if x+a-1>w or y+b-1>w:
                continue
            if a==b==1 and max(x,y)!=w:
                continue
            out.append(('hub',tuple(range(x,x+a)),tuple(range(y,y+b))))
    return out+[('farQ',(i,),()) for i in range(1,w+1)]+[('farP',(),(i,)) for i in range(1,w+1)]


def arms(m,w):
    typ,top,bot=m
    return list(itertools.product(top or (w+1,),bot or (w+1,))),1 if typ=='edge' else 2


def forbidden(x, lengths):
    return x in lengths


def graph(w,chosen):
    adj={i:{} for i in range(2*w+1)}
    def edge(a,b,label):
        adj.setdefault(a,{})[b]=label
        adj.setdefault(b,{})[a]=label
    for start in (0,w):
        edge(0,start+1,0)
        for j in range(1,w):
            edge(start+j,start+j+1,0)
    for k,(typ,top,bot) in chosen:
        if typ=='edge':
            edge(top[0],w+bot[0],k)
        if typ=='hub':
            for foot in list(top)+[w+i for i in bot]:
                edge(2*w+k,foot,k)
    return adj


def bad_cycle(adj,lengths):
    def dfs(s,v,visited,labels,depth):
        if depth in lengths and s in adj[v]:
            return {e for e in labels+[adj[v][s]] if e}
        if depth>=max(lengths):
            return None
        for u,lab in adj[v].items():
            if u>s and u not in visited:
                ans=dfs(s,u,visited|{u},labels+[lab],depth+1)
                if ans is not None:
                    return ans
        return None
    for s in adj:
        ans=dfs(s,s,{s},[],1)
        if ans is not None:
            return ans
    return None


def audit(w,lengths):
    ms=modules(w)
    arm=[arms(m,w) for m in ms]
    known=[m[0] in ('edge','hub') for m in ms]
    solver=Solver(name='g4')
    counts=[0,0,0]
    for side in (1,2):
        for i in range(1,w+1):
            solver.add_clause([j+1 for j,m in enumerate(ms) if i in m[side]])
    for j,(a,la) in enumerate(arm):
        if known[j] and any(forbidden(x+y+la,lengths) for x,y in a):
            solver.add_clause([-j-1])
            continue
        for h,(b,lb) in enumerate(arm[:j]):
            impossible=False
            for (x,y),(z,t) in itertools.product(a,b):
                length=abs(x-z)+abs(y-t)
                # Beyond the box use only strict reversed order. If the two
                # unknown far ends lie on the same axis they both appeared
                # at w+1 here and do not impose a false ordering.
                if (x-z)*(y-t)<0 and length>la+lb:
                    impossible=True
                if known[j] and known[h] and forbidden(length+la+lb,lengths):
                    impossible=True
                if impossible:
                    break
            if ms[j][0]==ms[h][0]=='hub' and (len(set(ms[j][1])&set(ms[h][1]))+len(set(ms[j][2])&set(ms[h][2]))>=2):
                impossible=True
            if impossible:
                solver.add_clause([-j-1,-h-1])
                counts[0]+=1
    while solver.solve():
        chosen=[(lit,ms[lit-1]) for lit in solver.get_model() if 0<lit<=len(ms)]
        block=bad_cycle(graph(w,chosen),lengths)
        if block is None:
            print(w,'relaxed model',[(m[0],m[1],m[2]) for _,m in chosen],counts,flush=True)
            return True
        solver.add_clause([-lit for lit in block])
        counts[1]+=1
    print(w,'infeasible',counts[:2],flush=True)
    return False


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('widths',type=int,nargs='+')
    ap.add_argument('--max-dyadic',type=int,default=8)
    args=ap.parse_args()
    lengths={1<<k for k in range(2,args.max_dyadic.bit_length())}
    for w in args.widths:
        audit(w,lengths)
