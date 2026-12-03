"""Emit literal finite witnesses for the abelian-cover G78 argument."""
from pathlib import Path
from itertools import combinations
import json
from pole_covers import graph6,LIB,bits
from quotient_network import path_list

D=Path(__file__).resolve().parent
g=graph6(LIB['A7']);V=set(range(7))
def ls(x):return '['+','.join(map(str,x))+']'
def ar(x):return '#'+ls(x)
def pairs(x):return ls(f'({a},{b})' for a,b in x)
edges=[(u,v) for u,row in enumerate(g) for v in bits(row) if u<v]
stems=[];families=[];maxcost=[]
for eid,e in enumerate(edges):
    x,y=e;h=g.copy();h[x]^=1<<y;h[y]^=1<<x;circuits=path_list(h,V,x,y)
    for s in range(3):
        data={}
        for c in circuits:
            for z in c:
                if s in c and z!=s:continue
                for p in path_list(g,(V-set(c))|{z},s,z):
                    data[len(c)+2*(len(p)-1)]=(c,p)
        costs=sorted(data);maxcost.append(costs)
        stems.append(ar(f'({ls(data[k][0])},{ls(data[k][1])})' for k in costs))
    for a,b in combinations(range(3),2):
        paths=path_list(g,V,a,b)
        for mask in range(1,1<<len(paths)):
            pot=[None]*7;S=set();chosen=[];ok=True
            for j,p in enumerate(paths):
                if not mask>>j&1:continue
                chosen.append(p);z=0;S.add(len(p))
                for i,u in enumerate(p):
                    if i:z+=int((p[i-1],u)==e)-int((u,p[i-1])==e)
                    if pot[u] is not None and pot[u]!=z:ok=False;break
                    pot[u]=z
                if not ok:break
            L,U=min(S),max(S)
            if ok and U+2>=2*L and all(y-x<=4 for x,y in zip(sorted(S),sorted(S)[1:])):
                w=[next(p for p in chosen if len(p)==i) for i in sorted(S)]
                families.append(f'⟨{ls(v or 0 for v in pot)},{ls(ls(p) for p in w)}⟩');break
        else:raise AssertionError((eid,e,a,b))
pick=[]
for F in maxcost:
    row=[]
    for G in maxcost:
        i,j=next((i,j) for i,x in enumerate(F) for j,y in enumerate(G) if x+y+2 in (8,16))
        row.append(f'({i},{j})')
    pick.append(ar(row))

network=json.loads((D/'G78_network.json').read_text());q=network['quotient'];parts=list(map(set,network['parts']))
G=graph6((D/'exoo_g78_correct.g6').read_text().strip());marks=[0];rings=[]
for v in range(1,10):
    S=parts[v];idx={}
    for w in q[v]:idx[w]=next(x for x in S if any(G[x]>>j&1 for j in parts[w]))
    bad=next({a,b} for a,b in combinations(q[v],2) if min(map(len,path_list(G,S,idx[a],idx[b])))==4)
    marks.append(next(iter(set(q[v])-bad)))
def rec(p):
    if len(p)>2 and p[0] in q[p[-1]] and p[1]<p[-1]:rings.append(p)
    for v in q[p[-1]]:
        if v>p[0] and v not in p:rec([*p,v])
for u in range(1,10):rec([u])
selection=[]
for mask in range(512):
    def active(v):return mask>>(v-1)&1
    if any(active(v) and active(w) for v in range(1,10) for w in q[v] if w):
        selection.append(0);continue
    def score(p):
        return sum(-2 if active(v) else (1 if marks[v] in (p[i-1],p[(i+1)%len(p)]) else -1) for i,v in enumerate(p))
    selection.append(next(i for i,p in enumerate(rings) if score(p)>=0))

template=(D/'g78_checks.in').read_text(encoding='utf-8')
for k,v in dict(EDGES=ar(f'({a},{b})' for a,b in edges),STEMS=ar(stems),FAMILIES=ar(families),
                SELECT=ar(pick),QUOTIENT=ar(ls(row) for row in q),MARKS=ar(marks),
                RINGS=ar(ls(row) for row in rings),CHOICES=ar(selection)).items():
    template=template.replace('@'+k+'@',v)
(D/'AbelianG78Checks.lean').write_text(template,encoding='utf-8')
