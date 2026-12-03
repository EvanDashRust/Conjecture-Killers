"""Rotation-independent two-port obstructions in bare/pentagon quotient graphs."""
from collections import deque,Counter
from itertools import combinations,permutations
from pathlib import Path
import json,subprocess,sys,random
from rotation_incremental import HERE,code_graph


def universal_length(h):
    p=4
    while p<4*h:p*=2
    return p<=5*h


def path(g,a,b,omit,dist):
    to_end={b:0};queue=deque([b])
    while queue:
        v=queue.popleft()
        for w in g[v]:
            if w!=omit and w not in to_end:to_end[w]=to_end[v]+1;queue.append(w)
    def run(v,left,used):
        if v==b:return left==0
        if left<=0 or to_end.get(v,dist+1)>left:return False
        for w in g[v]:
            if w not in used and run(w,left-1,used|{w}):return True
        return False
    return run(a,dist,{a,omit})


def bound(g,cap):
    pent=[v for v,r in enumerate(g)if len(r)==5];hmax=min(len(pent),cap)
    opts={}
    for v in pent:
        a,*rest=sorted(g[v]);opts[v]=[(a,)+p for p in permutations(rest)if p[0]<p[-1]]
    known={v:set()for v in pent}
    for h in range(2,hmax+1):
        if not universal_length(h):continue
        for v in pent:
            for a,b in combinations(sorted(g[v]),2):
                if (a,b)in known[v]:continue
                if path(g,a,b,v,2*h-2):
                    known[v].add((a,b));opts[v]=[r for r in opts[v]if (r.index(a)-r.index(b))%5 in (1,4)]
                    if not opts[v]:return h,v,len(known[v])
    return None


def gq24():
    def quad(x):
        b=[x>>i&1 for i in range(6)]
        return (b[0]*b[1]+b[2]*b[3]+b[4]+b[4]*b[5]+b[5])%2
    pts=[x for x in range(1,64)if not quad(x)]
    lines=sorted({tuple(sorted((x,y,x^y)))for x,y in combinations(pts,2)if x^y in pts})
    assert len(pts)==27 and len(lines)==45
    g=[set()for _ in range(72)]
    for j,line in enumerate(lines,27):
        for x in line:
            k=pts.index(x);g[k].add(j);g[j].add(k)
    return g


if __name__=='__main__':
    k=int(sys.argv[1]);cap=int(sys.argv[2])
    if k==27:
        print('GQ(2,4)',bound(gq24(),cap),flush=True)
    else:
        cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-genbg -qcd5:3D5:3 {k} {5*k//3}'
        r=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],capture_output=True,text=True,check=True)
        stats=Counter();miss=[]
        for code in r.stdout.splitlines():
            b=bound(code_graph(code),cap);stats[b[0]if b else 0]+=1
            if not b:miss.append(code)
        (HERE/f'pent_forced_{k}_{cap}.json').write_text(json.dumps(dict(counts=stats,missed=miss)))
        print(k,stats,flush=True)
