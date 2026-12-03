"""Forward branched double covers of graphs with a small number of degree-two vertices.

Every vertex is either fixed or split into two vertices, and unsplit edges
between fixed vertices stay simple. Only sign choices on cotree edges of
the split induced graph matter after changing vertex-fiber labels. A path
that joins distinct fixed vertices through split vertices doubles to a
cycle independently of all signs. Enumerate the original graph cycles of
each surviving physical lift; no voltage-only acceptance is used.
"""
from pathlib import Path
import argparse
import json
import sys
from collections import Counter
from itertools import combinations

base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'constructions'))
from fused import code_graph

def bits(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x-=b

def power(d):return d>=2 and (d&(d-1))==0

def first_cycle(adj):
    n=len(adj)
    for size in [4,8,16,32,64,128]:
        if size>n:break
        for a in range(n):
            def visit(v,seen,path):
                if len(path)==size:return path if a in adj[v] else None
                for w in adj[v]:
                    if w>a and not (seen>>w)&1:
                        got=visit(w,seen|(1<<w),path+(w,))
                        if got:return got
            got=visit(a,1<<a,(a,))
            if got:return got

def forced(adj,S):
    U=(1<<len(adj))-1-S
    for root in bits(U):
        def walk(v,visited,depth):
            touching=adj[v]&U&~((1<<(root+1))-1)
            if touching and power(depth+1):return True
            return any(walk(w,visited|(1<<w),depth+1) for w in bits(adj[v]&S&~visited))
        if any(walk(w,1<<w,1) for w in bits(adj[root]&S)):return True
    return False

def cotree(adj,S):
    visited=0;tree=set()
    for root in bits(S):
        if (visited>>root)&1:continue
        stack=[root];visited|=1<<root
        while stack:
            v=stack.pop()
            for w in bits(adj[v]&S&~visited):
                visited|=1<<w;stack.append(w);tree.add(tuple(sorted((v,w))))
    return [(u,v) for v in bits(S) for u in bits(adj[v]&S&((1<<v)-1)) if (u,v) not in tree]

def build(adj,S,cot,mask):
    order=len(adj);scan=order
    twin=list(range(order))
    for i in bits(S):twin[i]=scan;scan+=1
    g=[set() for _ in range(scan)]
    flipped={e for j,e in enumerate(cot) if (mask>>j)&1}
    def edge(x,y):g[x].add(y);g[y].add(x)
    for b in range(order):
        for a in bits(adj[b]&((1<<b)-1)):
            if (a,b) in flipped:edge(a,twin[b]);edge(twin[a],b)
            else:edge(a,b);edge(twin[a],twin[b])
    return g

def check(code,goal,counts,good):
    graph=code_graph(code)
    n=len(graph)
    adj=[sum(1<<v for v in row) for row in graph]
    roots=sum(1<<i for i,row in enumerate(graph) if len(row)==2)
    for S in range(1,(1<<n)-1):
        k=2*(roots&S).bit_count()+sum(not (adj[v]&S) for v in bits(roots&~S))
        if k>goal:continue
        counts['degree']+=1
        if any((adj[v]&~S).bit_count()>=2 for v in bits(S)):continue
        counts['passes_C4']+=1
        if forced(adj,S):continue
        counts['branch_feasible']+=1
        cot=cotree(adj,S)
        for sign in range(1<<len(cot)):
            counts['voltages']+=1
            lift=build(adj,S,cot,sign)
            assert min(map(len,lift))>=2 and sum(len(row)==2 for row in lift)==k
            fail=first_cycle(lift)
            if fail:
                counts['C'+str(len(fail))]+=1
            else:
                counts['witness'+str(k)]+=1
                key=(len(lift),k)
                if key not in good:
                    good[key]=(code,S,sign,[sorted(r) for r in lift])
                    print('WITNESS',len(lift),k,code,S,sign,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--goal',type=int,default=3)
    parser.add_argument('--library',nargs='*')
    parser.add_argument('--out')
    args=parser.parse_args()
    seeds=['Bw','FANTO','FCS~?','N???GgIcAOEAIA`OGS?','GCQbeW','GCQeJo']
    for f in args.library or []:
        seeds.extend(line.split()[-1] for line in (base.parent/'constructions'/f).read_text().splitlines() if line)
    total=Counter();good={}
    for i,c in enumerate(dict.fromkeys(seeds)):
        check(c,args.goal,total,good)
        if i%250==249:print('bases',i+1,dict(total),flush=True)
    print('bases',len(set(seeds)),dict(total),flush=True)
    if args.out:
        (base/args.out).write_text(json.dumps({'counts':dict(total),'witnesses':list(good.values())},indent=2))
