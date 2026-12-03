"""Generate transparent certificates for dyadic path descent on an orbit ring."""
from collections import deque
from pathlib import Path

base=Path(__file__).resolve().parent

def vals(mask,cap):return [a for a in range(1,cap+1) if (mask>>a)&1]
def mask(vals):return sum(1<<a for a in set(vals))
def ev(k,a):return mask([4*i-1 for i in range(1,min(k,8)+1)]+[2*x for x in vals(a,16)])
def od(k,b):return mask([4*i+1 for i in range(1,min(k,7)+1)]+[2*x-2 for x in vals(b,17) if x>=2])
def step(s):
    k,a,b,elig=s
    e=ev(k,a);o=od(k,b);en=ev(k+1,b)
    return [(min(2*k,32),e,o,1),(min(2*k+1,32),o,en,0)]
root=(1,4,24,1)
big=[root];idx={root:0}
for st in big:
    for z in step(st):
        if z not in idx:idx[z]=len(big);big.append(z)

P32=sorted({2}|{s[1] for s in big}); P16=sorted({p%2**17 for p in P32})
flags={2:0}
for k,a,b,e in big:
    m=a%2**17
    assert m not in flags or flags[m]==e;flags[m]=e

def table(labels,d,cap):
    goal={1<<j for j in range(1,cap.bit_length())}
    spec=[vals(p,cap) for p in labels]
    return [sum(1<<j for j,B in enumerate(spec) if not any(a+b+2*d in goal for a in A for b in B)) for A in spec]

cap=16;n=len(P16);w=7;full=(1<<n)-1
allowed=[table(P16,d,cap) for d in range(1,w+1)]
init=(full,)*w;states=[init];ids={init:0};rows=[]
for s in states:
    row=[]
    for j in range(n):
        t=tuple(a&col[j] for a,col in zip(s[1:]+(full,),allowed))
        if not (s[0]>>j)&1 or not all(t):row.append(0);continue
        if t not in ids:ids[t]=len(states);states.append(t)
        row.append(ids[t]+1)
    rows.append(row)

# Condensation ranks increase strictly between SCCs. Inside recurrent
# SCCs a phase bit alternates, and phase 0 uses only eligible branches.
def reachable(i):
    q=[i];seen={i}
    for a in q:
        for v in rows[a]:
            if v and v-1 not in seen:q.append(v-1);seen.add(v-1)
    return seen
reach=[reachable(i) for i in range(len(states))]
components={tuple(sorted(j for j in rs if i in reach[j])) for i,rs in enumerate(reach)}
by={i:ci for ci,c in enumerate(components) for i in c}
m=len(components);comp=list(components)
parents=[set() for _ in comp]
for i,row in enumerate(rows):
    for v in row:
        if v and by[i]!=by[v-1]:parents[by[v-1]].add(by[i])
def rank(c):return max((rank(k)+1 for k in parents[c]),default=0)
rankBy=[rank(by[i]) for i in range(len(states))];phase=[2]*len(states)
for compo in comp:
    if len(compo)==1 and compo[0]+1 not in rows[compo[0]]:continue
    start=compo[0];color={start:0};queue=[start]
    for a in queue:
        for j,v in enumerate(rows[a]):
            u=v-1
            if u not in compo:continue
            if u not in color:color[u]=1-color[a];queue.append(u)
            assert color[u]==1-color[a]
    badcols={color[a] for a in compo for j,v in enumerate(rows[a]) if v-1 in compo and not flags[P16[j]]}
    assert len(badcols)==1
    bad,=badcols
    for a in compo:phase[a]=int(color[a]==bad)

def ls(items):return '['+','.join(str(x) for x in items)+']'
def arr(items):return '#'+ls(items)
def rowsL(m):return ls(ls(row) for row in m)
def rowsA(m):return arr(arr(row) for row in m)

data={
    'PROFILE_STATES':arr('⟨'+','.join(map(str,row))+'⟩' for row in big),
    'PROFILE_TYPES32':arr(P32),'PROFILE_TYPES16':arr(P16),'ELIGIBLE16':arr(flags[p] for p in P16),
    'PROFILE_CHILDREN':rowsA([[idx[q] for q in step(s)] for s in big]),
    'ALLOWED_TABLE':rowsA(allowed),
    'AUTOMATON_STATES':arr('⟨'+arr(s)+f',{r},{c}⟩' for s,r,c in zip(states,rankBy,phase)),
    'AUTOMATON_EDGES':rowsA(rows),
    'SMALL_ALLOWED':rowsA([table(P32,d,32) for d in range(7)]),
}
template=(base/'2026-11-28_orbit_phase_template.in').read_text(encoding='utf-8')
for k,v in data.items():template=template.replace(k,v)
output=base/'2026-11-28_OrbitRingPhase.lean'
output.write_text(template,encoding='utf-8')
print(len(big),len(P32),len(P16),len(states),len(comp),output.stat().st_size)
