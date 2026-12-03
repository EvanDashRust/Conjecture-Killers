"""Find cyclic words that may use a cactus branch without an ordinary profile."""
from collections import Counter
from cactus_closure import closure,members
from cactus_leaf import labels,profile
from functools import lru_cache


def inspect(N,cap,limit=500000):
    ord_exact=[sum(1<<x for x in profile(i)) for i in range(2*cap)]
    obst={q for q in N if not any(q&t==t for t in ord_exact)}
    mask=(1<<(cap+1))-1
    o={sum(1<<x for x in s) for s in labels(cap)[0]}
    alt={m&mask for m in obst}
    alt=sorted(x for x in alt if not any(z!=x and z&x==z for z in alt))
    types=sorted(o)+alt; cutoff=len(o);full=(1<<len(types))-1;wid=cap//2-1
    def allowed(x,y,d):return all(not (0<=t-a-2*d<=cap and (y>>(t-a-2*d)&1)) for t in (2**j for j in range(1,cap.bit_length())) for a in members(x))
    tab=[tuple(sum(1<<i for i,y in enumerate(types) if allowed(x,y,d)) for d in range(1,wid+1)) for x in types]
    start=(full,)*wid;states=[start];idx={start:0};adj=[]
    for st in states:
        row=[];z=st[0]
        while z:
            bit=z&-z;z-=bit;j=bit.bit_length()-1
            dest=tuple(a&b for a,b in zip(st[1:]+(full,),tab[j]))
            if not all(dest):continue
            if dest not in idx:
                if len(idx)>=limit:raise ValueError((cap,'size cap',limit))
                idx[dest]=len(states);states.append(dest)
            row.append((j,idx[dest]))
        adj.append(row)
    import sys
    sys.setrecursionlimit(max(10000,2*len(states)))
    stamp=0;stack=[];active=set();disc={};low={};hist=Counter();recurrent=set();cyclic_states=set()
    def dfs(s):
        nonlocal stamp
        low[s]=disc[s]=stamp;stamp+=1;stack.append(s);active.add(s)
        for _,to in adj[s]:
            if to not in disc:dfs(to);low[s]=min(low[s],low[to])
            elif to in active:low[s]=min(low[s],disc[to])
        if low[s]!=disc[s]:return
        cc=set()
        while True:
            to=stack.pop();active.remove(to);cc.add(to)
            if to==s:break
        labels0={j for i in cc for j,to in adj[i] if to in cc}
        if not labels0:return
        hist[len(cc)]+=1
        recurrent.update(labels0)
        cyclic_states.update(cc)
    dfs(0)
    residual=[members(types[i]) for i in sorted(recurrent) if i>=cutoff]
    print('cap',cap,'rawN',len(N),'residual N',len(obst),'truncated distinct minimal',len(alt),'states',len(states),'SCC',dict(hist),'recurrent residues',residual,flush=True)
    if not residual:
        pred=[[] for _ in states]
        for i,row in enumerate(adj):
            for j,v in row:pred[v].append(i)
        @lru_cache(None)
        def pre(u):
            if u in cyclic_states:return float('inf')
            return max([pre(v)+1 for v in pred[u]],default=0)
        @lru_cache(None)
        def post(u):
            if u in cyclic_states:return float('inf')
            return max([post(v)+1 for _,v in adj[u]],default=0)
        edge_bounds=[min(pre(i),post(v)) for i,row in enumerate(adj) for j,v in row if j>=cutoff]
        print('residual edges',len(edge_bounds),'maximum min(prior steps,next steps)',max(edge_bounds,default=-1),flush=True)
    return residual


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('oldcap',type=int);p.add_argument('circ',type=int);p.add_argument('caps',type=int,nargs='+');a=p.parse_args()
    N,_,_=closure(a.oldcap,[k for k in range(3,a.circ+1) if k&(k-1)],report=False)
    for cap in a.caps:inspect(N,cap)
