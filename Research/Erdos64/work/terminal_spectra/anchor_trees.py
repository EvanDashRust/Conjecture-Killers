"""Exact parity-locking and dyadic tests for a six-port alternating-C8 anchor."""
from functools import cache
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
P=(1,3,4,6,8,9)
E=[(o+i,o+(i+1)%5) for o in (0,5) for i in range(5)]+[(0,5),(2,7)]
COL=[int(i not in P) for i in range(10)]

def trees():
    result=[[(P[j],10) for j in range(3)]]
    for j in range(3,6):
        out=[]
        for es in result:
            for i,(u,v) in enumerate(es):
                z=8+j
                out.append(es[:i]+es[i+1:]+[(u,z),(v,z),(P[j],z)])
        result=out
    return result

def scores():
    table={}
    for col in range(1<<9):
        key=sum(((col>>v)&1)<<i for i,v in enumerate(P))
        cost=sum(not((col>>a^col>>b)&1) for a,b in E)
        table[key]=min(table.get(key,99),cost)
    for c in range(64):
        table[c]=min(table.get(c,99),table.get(63^c,99))
    return table

def expand(es,inner_mask,extra):
    color=COL+[inner_mask>>j&1 for j in range(4)]
    edge=list(E)
    for i,(u,v) in enumerate(es):
        k=2-(color[u]^color[v])+2*extra[i]
        for _ in range(k-1):
            mid=len(color);color.append(1-color[u]);edge.append((u,mid));u=mid
        assert color[u]!=color[v]
        edge.append((u,v))
    return color,edge

def cycles(color,edges):
    adj=[[] for _ in color]
    for a,b in edges:
        f=int(color[a]==color[b])
        adj[a].append((b,f));adj[b].append((a,f))
    for a in range(len(color)):
        def visit(v,first,used,f):
            for w,g in adj[v]:
                if w==a and first<v and used.bit_count()>=3:
                    yield used.bit_count(),f+g
                if w>a and not used>>w&1:
                    yield from visit(w,first,used|(1<<w),f+g)
        for b,f in adj[a]:
            if b>a:yield from visit(b,b,(1<<a)|(1<<b),f)

def run():
    st=scores(); locks=[];sc=Counter();sizes=Counter();safe=[]
    for idx,es in enumerate(trees()):
        best=99
        for pm in range(32):
            pc={v:pm>>i&1 for i,v in enumerate(P)}
            penalty=99
            for vals in product(range(2),repeat=4):
                flip={**pc,**dict(enumerate(vals,10))}
                penalty=min(penalty,sum(flip[a]!=flip[b] for a,b in es))
            best=min(best,st[pm]+penalty)
        sc[best]+=1
        if best!=4:continue
        locks.append(idx)
        for inner in range(16):
            for more in ((),*((i,) for i in range(9))):
                extra=[int(i in more) for i in range(9)]
                col,edge=expand(es,inner,extra)
                d=len(col)-14
                if d>3:continue
                sizes[d]+=1
                c=set(cycles(col,edge))
                if any(n in (4,8,16) and m in (0,2) for n,m in c):continue
                safe.append(dict(tree=idx,inner=inner,extra=more,ports=d,spectra=sorted(c)))
    report=dict(tree_optima=dict(sc),lock_trees=locks,small_ports=dict(sizes),survivors=safe)
    print(dict(sc),'locked',len(locks),'small instances',dict(sizes),'survivors',len(safe))
    (HERE/'anchor_trees.json').write_text(json.dumps(report,indent=1)+'\n')
if __name__=='__main__':run()
