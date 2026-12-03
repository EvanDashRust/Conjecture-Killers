"""Compatibility of matching new degree-two ports in a 3-subdivision
of K_{a,b}. Every port is labeled by its side and the original edge's
row/column. Independently permuting rows and columns is an automorphism.
"""
import argparse
import json
from pathlib import Path
from itertools import combinations
from augment_subdivisions import seed
from parity_search import bits


def normalize(points):
    rows={};cols={};canon=[]
    for s,i,j in points:
        if i not in rows:rows[i]=len(rows)
        if j not in cols:cols[j]=len(cols)
        canon.append((s,rows[i],cols[j]))
    return tuple(canon)


def path(adj,s,t,d):
    def visit(v,used,budget):
        if v==t:return (v,) if budget==0 else None
        if budget==0:return None
        for w in bits(adj[v]&~used):
            found=visit(w,used|(1<<w),budget-1)
            if found:return (v,)+found
        return None
    return visit(s,1<<s,d)


def check(a,b,cut=32):
    edges=[(i,a+j) for i in range(a) for j in range(b)]
    g=seed(a+b,edges,3)
    labels=[(s,i,j) for s in range(2) for i in range(a) for j in range(b)]
    num=lambda t:a+b+2*(t[1]*b+t[2])+t[0]
    singles={};pairs={}
    for x,y in combinations(labels,2):
        key=normalize((x,y))
        if key in singles:continue
        u,v=num(x),num(y)
        if g[u]>>v&1:singles[key]='adjacent';continue
        if x[0]==y[0]:singles[key]=None;continue
        bad=None
        for p in (4,8,16,32,64):
            if p>min(len(g),cut):break
            if found:=path(g,u,v,p-1):bad=(p,found);break
        singles[key]=bad
    for fp,blocked in singles.items():
        if blocked:continue
        x,y=fp;u,v=num(x),num(y);h=g[:];h[u]|=1<<v;h[v]|=1<<u
        for z,t in combinations(labels,2):
            if z in fp or t in fp or singles[normalize((z,t))]:continue
            key=normalize((x,y,z,t))
            if key in pairs:continue
            w,q=num(z),num(t);bad=None
            for p in (4,8,16,32,64):
                if p>min(len(g),cut):break
                if found:=path(h,w,q,p-1):bad=(p,found);break
            pairs[key]=bad
    return dict(a=a,b=b,max_checked=cut,
                singles=[(k,v) for k,v in singles.items()],
                pairs=[(k,v) for k,v in pairs.items()])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('a',type=int);ap.add_argument('b',type=int)
    ap.add_argument('cut',type=int);ap.add_argument('out',type=Path);args=ap.parse_args()
    data=check(args.a,args.b,args.cut);args.out.write_text(json.dumps(data))
    for k in ('singles','pairs'):
        print(k,len(data[k]),'surviving',sum(v is None for _,v in data[k]))
