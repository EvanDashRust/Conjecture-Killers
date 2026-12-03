"""Symbolic test on one actual three-face patch of the hard crossing graph.
A relation is an integer vector of face voltages that sums to zero in an
arbitrary abelian deck group. A physical winding word is adequate if it
closes and repeated base branch vertices have distinct lifted sheets.
Branch on every collision that could spoil a chosen word.
"""
from itertools import combinations
from collections import defaultdict,Counter
from functools import lru_cache
import json
from prisms import HERE


def hnf(rows):
    rows=[list(a) for a in rows if any(a)]
    fixed=0
    for j in range(3):
        while True:
            below=[i for i in range(fixed,len(rows)) if rows[i][j]]
            if not below:break
            i=min(below,key=lambda i:abs(rows[i][j]))
            rows[fixed],rows[i]=rows[i],rows[fixed]
            if rows[fixed][j]<0:rows[fixed]=[-z for z in rows[fixed]]
            for i in below:
                if i==fixed:continue
                q=rows[i][j]//rows[fixed][j]
                rows[i]=[a-q*b for a,b in zip(rows[i],rows[fixed])]
            if all(not row[j] for row in rows[fixed+1:]):break
        if not any(row[j] for row in rows[fixed:]):continue
        for i in range(fixed):
            q=rows[i][j]//rows[fixed][j]
            rows[i]=[a-q*b for a,b in zip(rows[i],rows[fixed])]
        fixed+=1
    return tuple(map(tuple,rows[:fixed]))


def reduce_vec(x,H):
    for row in H:
        j=next(i for i,t in enumerate(row) if t)
        q=x[j]//row[j]
        x=tuple(a-q*b for a,b in zip(x,row))
    return x


def canonical(x):
    return min(x,tuple(-z for z in x))


ZERO=(0,0,0)
UNITS=((1,0,0),(0,1,0),(0,0,1))


def walks(cols,targets):
    g=defaultdict(list)
    def add(u,v,w,label):
        g[u].append((v,w,label))
        g[v].append((u,w,tuple(-x for x in label)))
    for i,(r,a,b) in enumerate(cols):
        add(2*i,2*i+1,r,ZERO)
        if i<3:
            add(2*i,2*i+2,a,ZERO)
            add(2*i+1,2*i+3,b,UNITS[i])
    bank={}
    for root in g:
        def dfs(v,prev,cost,total,trace):
            if v==root and cost in targets and trace[1][0]<prev:
                hits=defaultdict(list)
                for a,t in trace[:-1]:
                    hits[a].append(t)
                coll={canonical(tuple(x-y for x,y in zip(a,b)))
                      for hh in hits.values() for a,b in combinations(hh,2)}
                if ZERO not in coll:
                    key=canonical(total),tuple(sorted(coll))
                    if key not in bank or cost<bank[key][0]:
                        bank[key]=(cost,tuple(a for a,t in trace))
            for u,w,delta in g[v]:
                if u==prev or u<root or cost+w>max(targets):continue
                step=tuple(x+y for x,y in zip(total,delta))
                # Coincidence in the free abelian cover survives every quotient.
                if (u,step) in trace and not (u==root and cost+w in targets):continue
                dfs(u,v,cost+w,step,trace+[(u,step)])
        dfs(root,-1,0,ZERO,[(root,ZERO)])
    return bank


def proof(cols,targets):
    bank=walks(cols,targets)
    nodes={}
    @lru_cache(None)
    def search(H):
        key=str(H)
        if any(reduce_vec(e,H)==ZERO for e in UNITS):
            nodes[key]=dict(rel=H,zero_face=True)
            return True
        options=[]
        for (net,coll),(cost,trace) in bank.items():
            if reduce_vec(net,H)!=ZERO:continue
            if any(reduce_vec(x,H)==ZERO for x in coll):continue
            children={hnf((*H,x)) for x in coll}
            actual=[h for h in children if all(reduce_vec(e,h)!=ZERO for e in UNITS)]
            options.append((len(actual),len(children),cost,trace,coll,children))
        options.sort(key=lambda z:z[:4])
        for _,__,cost,trace,coll,children in options:
            if all(search(h) for h in sorted(children)):
                nodes[key]=dict(rel=H,length=cost,walk=trace,children=sorted(children))
                return True
        nodes[key]=dict(rel=H,unresolved=True)
        return False
    ok=search(())
    return dict(success=ok,cols=cols,targets=targets,templates=len(bank),nodes=nodes)


if __name__=='__main__':
    data=json.loads((HERE/'completion_results.json').read_text())[-1]['result']['shape']['seed']
    cols=data[1:5]
    z=proof(cols,{8,16,32})
    z['targets']=sorted(z['targets'])
    (HERE/'abelian_window.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    print('success',z['success'],'templates',z['templates'],'nodes',len(z['nodes']),
          'unresolved',sum(bool(n.get('unresolved')) for n in z['nodes'].values()))
