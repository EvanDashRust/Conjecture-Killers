"""Search a local C5 rotation and an F2 edge signing with no 1-bad
simple cycle and with every 2-bad simple cycle signed oddly."""
from itertools import combinations, permutations
from pathlib import Path
from rotation_incremental import Solver,code_graph,HERE
from pent_degree_defects import cycles
import sys,subprocess,json

def solve(g):
    sat=Solver(name='cadical195');nv=0
    def new():
        nonlocal nv
        nv+=1;return nv
    def xor(a,b):
        u=new()
        for c in ([a,b,-u],[a,-b,u],[-a,b,u],[-a,-b,-u]):sat.add_clause(c)
        return u
    rot={};opts={};bits={};xs={}
    n=len(g)
    for v in range(n):
        a,*tail=sorted(g[v]);tail += list(range(-1,len(g[v])-6,-1));rs=[(a,)+t for t in permutations(tail)if t[0]<t[-1]];rot[v]=rs
        opts[v]=[new()for _ in rs];sat.add_clause(opts[v])
        for u,w in combinations(opts[v],2):sat.add_clause([-u,-w])
        for u,w in combinations(sorted(g[v]),2):
            bi=new();bits[v,u,w]=bi
            for op,r in zip(opts[v],rs):sat.add_clause([-op,-bi if (r.index(u)-r.index(w))%5 in (1,4) else bi])
    for v in range(n):
        for w in g[v]:
            if v<w:xs[v,w]=new()
    seen={0};todo=[0]
    for v in todo:
        for w in g[v]:
            if w not in seen:
                seen.add(w);todo.append(w);sat.add_clause([-xs[tuple(sorted((v,w)))]])
    cached={}
    def parity(es):
        es=tuple(sorted(es))
        if len(es)==1:return es[0]
        if es not in cached:cached[es]=xor(parity(es[:-1]),es[-1])
        return cached[es]
    count=0
    for c in cycles(g,set(range(n))):
        es=[];bs=[]
        for i,(v,a,b) in enumerate(c):
            w=c[(i+1)%len(c)][0];es.append(xs[tuple(sorted((v,w)))])
            bs.append(bits[v,a,b])
        ev=parity(es)
        for k in (1,2):
            for subset in combinations(bs,k):
                sat.add_clause(([]if k==1 else[ev])+[(-bi if bi in subset else bi)for bi in bs])
        count+=1
        if count%50==0 and not sat.solve():sat.delete();return None,count
    if sat.solve():
        model=set(sat.get_model());out=dict(rot=[next(r for r,o in zip(rot[v],opts[v])if o in model)for v in range(n)],neg=[e for e,x in xs.items() if x in model])
    else:out=None
    sat.delete();return out,count

if __name__=='__main__':
 n=int(sys.argv[1]);cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd5D5 {n}'
 rows=subprocess.check_output(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],text=True).splitlines()
 print('hosts',len(rows),flush=True);bad=[];tot=0
 for i,r in enumerate(rows):
  s,t=solve(code_graph(r));tot+=t
  if s is not None:bad.append(dict(g6=r,assignment=s));break
  if i%100==0:print(i,flush=True)
 (HERE/f'pent_signed_{n}.json').write_text(json.dumps(dict(hosts=len(rows),checked=i+1,bad=bad,cycles=tot)))
 print('tested',i+1,'failures',len(bad),flush=True)
