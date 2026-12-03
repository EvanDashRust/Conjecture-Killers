"""Detect power-of-two cycles forced in all covers by capped terminal paths.

Every simple cycle with a cap tail giving a dyadic lollipop length has
identity monodromy. Eliminate these relators in a free group. If a base
dyadic-cycle word becomes trivial, no choice of finite sheet permutations
can avoid the cap and base witnesses simultaneously.
"""
from collections import Counter
from pathlib import Path
from itertools import product
from time import perf_counter
import subprocess,sys,json
from selective_three import internal_tree
from three_caps import HERE,lib,C,code_graph


def reduced(w):
    out=[]
    for a in w:
        if out and out[-1]==-a:out.pop()
        else:out.append(a)
    return tuple(out)


def inv(w):
    return tuple(-a for a in reversed(w))


def cyclic(w):
    w=reduced(w)
    while w and w[0]==-w[-1]:w=w[1:-1]
    if not w:return ()
    return min(s[i:]+s[:i]for s in (w,inv(w))for i in range(len(s)))


def all_cycles(g):
    for root in range(len(g)):
        def go(v,p):
            if len(p)>=3 and root in g[v] and p[1]<v:yield p
            for w in g[v]:
                if w>root and w not in p:yield from go(w,p+(w,))
        yield from go(root,(root,))


def has_tail(g,c,ports,d):
    if d==0:return bool(set(c)&ports)
    forb=set(c)
    def visit(v,rest):
        if not rest:return v in ports
        for w in g[v]:
            if w in forb:continue
            forb.add(w);yes=visit(w,rest-1);forb.remove(w)
            if yes:return True
        return False
    return any(visit(v,d)for v in c)


def relation_data(g,target):
    _,cs=internal_tree(g,(1<<len(g))-1)
    dic={e:i+1 for i,e in enumerate(cs)}
    dic.update({(b,a):-i for (a,b),i in list(dic.items())})
    ids=set();must_move=set();ports={v for v,ns in enumerate(g)if len(ns)==2}
    for c in all_cycles(g):
        n=len(c)
        w=cyclic(tuple(s for j,v in enumerate(c)if(s:=dic.get((v,c[(j+1)%n]),0))))
        if n&(n-1)==0 and n<=target:must_move.add(w)
        for k in (4,8,16,32,64):
            z=k-n-2
            if k<=target and z>=0 and z%2==0 and has_tail(g,c,ports,z//2):
                ids.add(w);break
    return ids,must_move


def eliminate(ids,moves):
    ids=set(ids)-{()};moves=set(moves)
    if ids & moves:return 'direct lollipop',()
    steps=[]
    while () not in moves:
        options=[(len(w),abs(a),w) for w in ids for a in w
                 if sum(abs(b)==abs(a)for b in w)==1]
        if not options:return 'unresolved',tuple(steps)
        _,x,w=min(options);i=next(i for i,a in enumerate(w)if abs(a)==x)
        tail=w[i+1:]+w[:i];rewrite=inv(tail)if w[i]>0 else tail
        def sub(word):
            return cyclic(tuple(z for a in word for z in
                         (rewrite if a==x else inv(rewrite)if a==-x else (a,))))
        steps.append((x,rewrite));ids={sub(y)for y in ids}-{()};moves={sub(y)for y in moves}
        if ids & moves:return 'free-group relators',tuple(steps)
    return 'free-group relators',tuple(steps)


def run(n,target):
    command=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd2D3 {n}'
    raw=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',command],capture_output=True,text=True,check=True)
    counts=Counter();byport=Counter();surv=[];start=perf_counter()
    for code in raw.stdout.splitlines():
        g=code_graph(code);edges=[(a,b)for a in range(n)for b in sorted(g[a])if a<b]
        flat=(C.c_int*(2*len(edges)))(*(x for e in edges for x in e));t=lib.init(n,flat,len(edges))
        if not t:continue
        if lib.pathBarrier(target):
            status='two terminals'
        else:
            ids,moves=relation_data(g,target);status,steps=eliminate(ids,moves)
            if status=='unresolved':surv.append(code)
        counts[status]+=1;byport[t,status]+=1
    result=dict(n=n,target=target,counts=counts,byport={f'{t},{s}':k for (t,s),k in byport.items()},unresolved=surv)
    (HERE/f'cap_monodromy_{n}_{target}.json').write_text(json.dumps(result))
    print(n,counts,'seconds',round(perf_counter()-start,2),flush=True)

if __name__=='__main__':
    target=int(sys.argv[1])
    for n in map(int,sys.argv[2:]):run(n,target)
