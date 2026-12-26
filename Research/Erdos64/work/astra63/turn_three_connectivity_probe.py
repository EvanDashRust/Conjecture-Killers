"""Find strictly separated physical simple-cycle turn systems, checking all 2-cuts."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import math
import sys
import hashlib


def edges6(line):
    n=ord(line[0])-63
    bits=''.join(format(ord(c)-63,'06b') for c in line.strip()[1:])
    return n,[(u,v) for k,(u,v) in enumerate((u,v) for v in range(n) for u in range(v)) if bits[k]=='1']


def eligible(n,edges):
    row=[0]*n
    for u,v in edges:
        row[u]|=1<<v
        row[v]|=1<<u
    if any(not 3<=a.bit_count()<=4 for a in row):
        return False
    allmask=(1<<n)-1
    for u,v in combinations(range(n),2):
        rem=allmask^(1<<u)^(1<<v)
        seen=front=rem&-rem
        while front:
            b=front&-front
            front^=b
            nxt=row[b.bit_length()-1]&rem&~seen
            seen|=nxt
            front|=nxt
        if seen!=rem:
            return False
    return True


def turn_lists(n,edges):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    turns=[(u,v,w) for u,r in enumerate(adj) for v,w in combinations(sorted(r),2)]
    index={t:i for i,t in enumerate(turns)}
    def ix(u,v,w):
        return index[(u,min(v,w),max(v,w))]
    cycles=[]
    for s in range(n):
        def walk(p):
            end=p[-1]
            if len(p)>2 and s in adj[end] and p[1]<end:
                cycles.append([ix(v,p[k-1],p[(k+1)%len(p)]) for k,v in enumerate(p)])
            for v in sorted(adj[end]-set(p)):
                if v>s:
                    walk(p+[v])
        walk([s])
    triangles=[[ix(u,x,y) for x,y in combinations(triple,2)]
               for u,r in enumerate(adj) for triple in combinations(sorted(r),3)]
    return turns,cycles,triangles


def check(n,edges,digest=None,uniform=False):
    import numpy as np
    from scipy.optimize import linprog
    turns,cs,ts=turn_lists(n,edges)
    a=np.zeros((len(cs)+len(ts),len(turns)))
    for i,c in enumerate(cs):
        a[i,c]=1
    for j,t in enumerate(ts,len(cs)):
        a[j,t]=-1
    if uniform:
        deg=Counter(v for e in edges for v in e)
        target=[Fraction(1,deg[u]-1) for u,_,_ in turns]
        primal=linprog(np.zeros(len(cs)),A_eq=a[:len(cs)].T,b_eq=np.array(target,dtype=float),method="highs")
        if not primal.success:
            raise AssertionError(("uniform primal unavailable",n,edges,primal.message))
        f=[Fraction(float(x)).limit_denominator(1000000) for x in primal.x]
        weight=[Fraction(0)]*len(turns)
        for c,x in zip(cs,f):
            for k in c:
                weight[k]+=x
        assert weight==target and min(f)>=0
        digest.update(str([(i,str(x)) for i,x in enumerate(f) if x]).encode())
        return None
    if digest is not None:
        m=np.vstack((a.T,np.array([1]*len(cs)+[0]*len(ts))))
        rhs=np.zeros(len(turns)+1)
        rhs[-1]=1
        primal=linprog(np.zeros(len(a)),A_eq=m,b_eq=rhs,method="highs")
        if primal.success:
            f=[Fraction(float(x)).limit_denominator(1000000) for x in primal.x]
            weight=[Fraction(0)]*len(turns)
            for c,x in zip(cs,f[:len(cs)]):
                for k in c:
                    weight[k]+=x
            for t,x in zip(ts,f[len(cs):]):
                for k in t:
                    weight[k]-=x
            assert not any(weight) and min(f)>=0 and sum(f[:len(cs)])==1
            digest.update(str([(i,str(x)) for i,x in enumerate(f) if x]).encode())
            return None
    b=np.zeros(len(a))
    b[:len(cs)]=-1
    res=linprog(np.zeros(len(turns)),A_ub=a,b_ub=b,bounds=(None,None),method="highs")
    if res.status==2 and digest is None:
        return None
    if not res.success:
        raise RuntimeError(res.message)
    f=[Fraction(float(x)).limit_denominator(1000000) for x in res.x]
    den=math.lcm(*(v.denominator for v in f))
    val=[int(v*den) for v in f]
    assert all(sum(val[k] for k in c)<0 for c in cs)
    assert all(sum(val[k] for k in t)>=0 for t in ts)
    return {"order":n,"edges":edges,"cycle_count":len(cs),"local_triple_count":len(ts),
            "turn_dual":[[*u,v] for u,v in zip(turns,val)]}


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("graph6",nargs="+")
    p.add_argument("--deps")
    p.add_argument("--certificate")
    p.add_argument("--exact",action="store_true")
    p.add_argument("--uniform",action="store_true")
    a=p.parse_args()
    if a.deps:
        sys.path.insert(0,a.deps)
    for filename in a.graph6:
        reached=Counter()
        digest=hashlib.sha256() if a.exact or a.uniform else None
        for line in Path(filename).read_text().splitlines():
            n,e=edges6(line)
            if not eligible(n,e):
                continue
            reached[2*len(e)-3*n]+=1
            certificate=check(n,e,digest,a.uniform)
            if certificate:
                print("3-connected exact dual",line,json.dumps(certificate),flush=True)
                if a.certificate:
                    Path(a.certificate).write_text(json.dumps(certificate,indent=2)+"\n")
                sys.exit()
        print(Path(filename).name,"by number of quartic vertices",sorted(reached.items()),
              "uniform exact hash" if a.uniform else ("exact primal hash" if a.exact else "floating dual check"),
              digest.hexdigest() if digest else "",flush=True)
