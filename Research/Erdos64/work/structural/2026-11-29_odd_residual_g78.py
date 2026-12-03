"""Minimize odd physical links subject to carrying a fixed G78 C32 and using at least one odd link on it."""
from pathlib import Path
from itertools import combinations,product
import runpy,sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'constructions'/'rotation_deps'))
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
r=runpy.run_path(str(here/'2026-11-29_odd_residual.py'))
g=r['base']['graph6']((here.parent/'parity'/'exoo_g78_correct.g6').read_text()); n=len(g)
E=[(i,j) for i,row in enumerate(g) for j in r['bits'](row) if i<j]
def key(i,j):return E.index(tuple(sorted((i,j))))
s=lambda e:n+1+e
l=lambda e:n+len(E)+1+e
z=lambda i:1+i
F=[]
for i,j in E:
    e=key(i,j);F+= [[-s(e),z(i)],[-s(e),z(j)],[-z(i),-z(j),s(e)],[-l(e),-z(i)],[-l(e),-z(j)]]
for i,ng in enumerate(g):
    N=list(r['bits'](ng));L=[l(key(i,j)) for j in N]
    for p,q in combinations(L,2):F.append([-p,-q])
    for p,q in combinations([s(key(i,j)) for j in N],2):F.append([-p,-q])
    for W in product((0,1),repeat=3):
        clause=[z(i),*[-z(j) if h else z(j) for j,h in zip(N,W)]]
        if sum(W)==3:F.append(clause)
        elif sum(W)==1:F.append(clause+L)
        else:F.extend(clause+[-b] for b in L)
cy=[5,0,7,12,10,8,15,17,18,16,50,52,53,55,49,42,47,43,35,40,38,39,37,29,31,32,30,57,59,61,56,1]
for i,v in enumerate(cy):
    a,b=cy[i-1],cy[(i+1)%len(cy)]
    F.extend(([z(a),z(v),z(b)],[z(v),-z(a),z(b),l(key(v,b))],[z(v),z(a),-z(b),l(key(a,v))]))
edges=[key(i,j) for i,j in zip(cy,cy[1:]+cy[:1])]
F.append([*(s(e) for e in edges),*(l(e) for e in edges)])
odd=[*(s(e) for e in range(len(E))),*(l(e) for e in range(len(E)))]
color=lambda i:max(odd)+1+i
for u,nb in enumerate(g):
    F.append([-z(u),-color(u)])
    for v in r['bits'](nb):F.append([-z(u),z(v),color(v)])
    for v,w in combinations(list(r['bits'](nb)),2):
        F.extend(([color(u),color(v),color(w)],[-color(u),-color(v),-color(w)]))
top=color(n-1)
if '--maximum' in sys.argv:
    sec=[]
    for e,(u,v) in enumerate(E):
        a=top+e+1;sec.append(a)
        F.extend(([color(u),color(v),a],[-color(u),-color(v),a]))
    C=CardEnc.atmost(sec,22,top_id=sec[-1],encoding=EncType.seqcounter)
    F+=C.clauses;top=C.nv
if '--balanced' in sys.argv:
    for Z in ([s(e) for e in edges],[l(e) for e in edges]):
        C=CardEnc.equals(Z,1,top_id=top,encoding=EncType.seqcounter)
        F+=C.clauses;top=C.nv
for b in range(3,15):
    G=CardEnc.atmost(odd,b,top_id=top,encoding=EncType.seqcounter)
    with Solver(name='cadical195',bootstrap_with=F+G.clauses) as sol:
        yes=sol.solve()
        print('bound',b,'feasible',yes,flush=True)
        if yes:
            M=set(sol.get_model())
            S=sum(1<<i for i in range(n) if z(i) in M)
            short=[e for i,e in enumerate(E) if s(i) in M]
            long=[e for i,e in enumerate(E) if l(i) in M]
            routes=r['kernel'](g,S,short,long)
            positions=[i for i,v in enumerate(cy) if S>>v&1]
            gaps=[(j-i)%len(cy) for i,j in zip(positions,positions[1:]+positions[:1])]
            physical=set.union(*[{tuple(a),tuple(reversed(a))} for a in routes])
            for i,len_ in zip(positions,gaps):
                assert tuple((cy+cy)[i:i+len_+1]) in physical
            print('branches',list(r['bits'](S)),'short',short,'long',long,'macro cycle weights',gaps,
                  'monochromatic edges',sum((color(x) in M)==(color(y) in M) for x,y in E))
            break
