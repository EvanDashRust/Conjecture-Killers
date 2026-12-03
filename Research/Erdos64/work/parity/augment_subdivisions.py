"""Targeted greedy ear augmentation of dyadic-free subdivisions.

Try identifications, direct edges, and two-edge ears between deficient
vertices. Decide legality from exact simple path spectra, and cross-check
all final graphs up to the available time. Timeouts are unknown.
"""
import argparse
from pathlib import Path
import json
import random
from time import monotonic
from itertools import combinations
from parity_search import bits
from whitney_defects import edgelist,minimum


def complete(n):
    return list(combinations(range(n),2))


def seed(n,edges,r):
    out=[0]*n
    for a,b in edges:
        chain=[a]+list(range(len(out),len(out)+r-1))+[b]
        out.extend([0]*(r-1))
        for i,j in zip(chain,chain[1:]):out[i]|=1<<j;out[j]|=1<<i
    return out


def distances(adj,u,term,limit,deadline):
    out={v:0 for v in term if v!=u}
    target=sum(1<<v for v in out)
    def visit(v,used,d):
        if monotonic()>deadline:raise TimeoutError
        if d and (1<<v)&target:out[v]|=1<<d
        if d==limit:return
        for w in bits(adj[v]&~used):visit(w,used|(1<<w),d+1)
    visit(u,1<<u,0)
    return out


def augment(g,a,b,d):
    h=g[:]
    if d==1:h[a]|=1<<b;h[b]|=1<<a
    if d==2:
        u=len(h);h.append((1<<a)|(1<<b));h[a]|=1<<u;h[b]|=1<<u
    if d==0:
        assert a<b
        nh=[0]*(len(g)-1)
        mp=[i if i<b else a if i==b else i-1 for i in range(len(g))]
        for x,y in edgelist(g):
            xx,yy=mp[x],mp[y];nh[xx]|=1<<yy;nh[yy]|=1<<xx
        h=nh
    return h


def greedy(g,rng,deadline,allow,cap):
    moves=[]
    while len(moves)<cap:
        t=[v for v,x in enumerate(g) if x.bit_count()==2]
        if len(t)<=1:return g,moves,'target'
        powers=[1<<k for k in range(2,(len(g)+1).bit_length())]
        rng.shuffle(t);found=[]
        for i,u in enumerate(t):
            if i+1==len(t):break
            ds=distances(g,u,t[i+1:],max(powers),deadline)
            for v,data in ds.items():
                a,b=sorted((u,v))
                for d in allow:
                    if d==0 and (g[a]&(1<<b) or (g[a]&g[b])):continue
                    if d==1 and g[a]&(1<<b):continue
                    if any((data>>(p-d))&1 for p in powers if p<=len(g)+d-1):continue
                    # New edge, ear or identification creates exactly one
                    # additional path closure; any new simple cycle uses it.
                    found.append((a,b,d))
            if found and (rng.random()<0.6 or len(found)>80):break
        if not found:return g,moves,'stuck'
        mv=rng.choice(found);g=augment(g,*mv);moves.append(mv)
    return g,moves,'move-cap'


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('order',type=int);ap.add_argument('length',type=int)
    ap.add_argument('output',type=Path);ap.add_argument('--trials',type=int,default=10)
    ap.add_argument('--seconds',type=float,default=4);ap.add_argument('--seed',type=int,default=64064)
    args=ap.parse_args();edges=complete(args.order)
    assert args.length>1 and args.length&(args.length-1)
    g=seed(args.order,edges,args.length)
    with args.output.open('w') as f:
        for i in range(args.trials):
            try:
                h,mv,st=greedy(g,random.Random(args.seed+i),monotonic()+args.seconds,[0,1,2],100)
                data=dict(status=st,seed=args.seed+i,moves=mv,order=len(h),adj=h,
                          degree_two=sum(x.bit_count()==2 for x in h))
                try:data['whitney_minimum']=minimum(h)[0]
                except ValueError:pass
            except TimeoutError:data=dict(status='unknown-time',seed=args.seed+i)
            f.write(json.dumps(data)+'\n');f.flush()
            print({k:v for k,v in data.items() if k not in ('adj','moves')},flush=True)
