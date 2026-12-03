"""Adversarial pentagon rotations in a (5,3)-biregular quotient.

An alternating quotient cycle with exactly one nonconsecutive pentagon
turn lifts to all lengths in (3h,6h) coprime to 3 from a bare/pentagon
network, where h is its number of pentagons.
"""
from itertools import permutations,combinations
from collections import Counter
from time import perf_counter
from pathlib import Path
from rotation_incremental import Solver,code_graph,HERE
import json,subprocess,sys


def force(g,k,mode='one'):
    pent=[v for v in range(len(g))if len(g[v])==5]
    assert len(pent)==k
    sat=Solver(name='cadical195');nextvar=0;cs=[]
    def new():
        nonlocal nextvar
        nextvar+=1;return nextvar
    bad={};orders={};vars={}
    for v in pent:
        a,*others=sorted(g[v]);orders[v]=[(a,)+p for p in permutations(others)if p[0]<p[-1]]
        opts=[new()for _ in range(12)];vars[v]=opts
        sat.add_clause(opts)
        for x,y in combinations(opts,2):sat.add_clause([-x,-y])
        for x,y in combinations(sorted(g[v]),2):
            b=new();bad[v,x,y]=b
            for j,r in enumerate(orders[v]):
                is_bad=(r.index(x)-r.index(y))%5 not in (1,4)
                sat.add_clause([-opts[j],b if is_bad else -b])
    def candidates(order):
        for root in pent:
            def grow(v,p,d):
                if v in pent and len(p)>1:
                    ports=order[v];incoming=p[-2]
                else:ports=None
                for w in g[v]:
                    if ports is not None:
                        extra=int((ports.index(w)-ports.index(incoming))%5 not in (1,4))
                    else:extra=0
                    e=d+extra
                    if mode=='one' and e>1:continue
                    if w==root and len(p)>=4 and p[1]<v:
                        e+=int((order[root].index(v)-order[root].index(p[1]))%5 not in (1,4))
                        if helpful(len(p)//2,e,mode):yield p
                    elif w not in p and (w not in pent or w>root):
                        yield from grow(w,p+(w,),e)
            yield from grow(root,(root,),0)
    def helpful(h,d,mode):
        if mode=='one':return d==1
        if mode=='short':return d==1 or d==2 and (3*h+1)&(3*h)!=0
        if d==0:return False
        k=4
        while k<=6*h:
            if d==1:
                if 3*h<k<6*h:return True
            elif 3*h+d<=k<=6*h-d:return True
            k*=2
        return False
    seen=set();rounds=0
    while sat.solve():
        model=set(sat.get_model());order={v:orders[v][next(i for i,x in enumerate(vars[v])if x in model)]for v in pent}
        got=0
        for p in candidates(order):
            c=tuple(bad[v,*sorted((p[j-1],p[(j+1)%len(p)]))]for j,v in enumerate(p)if v in pent)
            key=tuple(sorted(c))
            if key in seen:continue
            seen.add(key);got+=1
            for d in range(len(c)+1):
                if not helpful(len(c),d,mode):continue
                for used in combinations(c,d):
                    s=set(used)
                    sat.add_clause([-x if x in s else x for x in c])
            if got>=12:break
        if not got:
            sat.delete();return order,len(seen),rounds
        rounds+=1
    sat.delete();return None,len(seen),rounds


def run(k,mode):
    b=5*k//3
    cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-genbg -qcd5:3D5:3 {k} {b}'
    os=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],capture_output=True,text=True,check=True)
    rows=os.stdout.splitlines();print('hosts',len(rows),flush=True)
    failures=[];hist=Counter();start=perf_counter()
    for i,code in enumerate(rows):
        g=code_graph(code);order,m,t=force(g,k,mode);hist[t]+=1
        if order:failures.append(dict(code=code,order=order))
        if i%100==0:print('progress',i,'failed',len(failures),flush=True)
    (HERE/f'one_pent_{k}_{mode}.json').write_text(json.dumps(dict(hosts=len(rows),failed=failures,rounds=hist)))
    print('k',k,mode,'hosts',len(rows),'failed',len(failures),'s',round(perf_counter()-start,2),flush=True)

def samples(k,mode,count):
    import random
    rng=random.Random(5064+k);nb=5*k//3
    hist=Counter();bad=[];start=perf_counter()
    for i in range(count):
        while True:
            slots=[v for v in range(k)for _ in range(5)];rng.shuffle(slots)
            triples=[slots[3*j:3*j+3]for j in range(nb)]
            if all(len(set(tri))==3 for tri in triples):break
        g=[set()for _ in range(k+nb)]
        for j,tri in enumerate(triples,k):
            for v in tri:g[v].add(j);g[j].add(v)
        order,cycles,iterations=force(g,k,mode);hist[iterations]+=1
        if order:bad.append(dict(graph=[sorted(r)for r in g],rotation=order))
        if i%25==0:print(i,'failures',len(bad),flush=True)
    (HERE/f'one_pent_sample_{k}_{mode}.json').write_text(json.dumps(dict(sample=count,failed=bad,hist=hist)))
    print(k,count,'failures',len(bad),'seconds',round(perf_counter()-start,2),flush=True)

if __name__=='__main__':
    if len(sys.argv)>3:samples(int(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
    else:run(int(sys.argv[1]),sys.argv[2])
