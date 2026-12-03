"""Emit explicit modulo-three row combinations and switching-isomorphism witnesses."""
from itertools import combinations, permutations
from pathlib import Path

base=Path(__file__).resolve().parent
edges=list(combinations(range(6),2))
ids={edge:i for i,edge in enumerate(edges)}
circs=[]
for l in range(3,7):
    for vv in combinations(range(6),l):
        for ord in permutations(vv[1:]):
            if ord[0]>=ord[-1]:continue
            vs=(vv[0],)+ord
            c=sum(1<<ids[tuple(sorted((a,b)))] for a,b in zip(vs,vs[1:]+vs[:1]))
            circs.append((c,vs))

def norm(p):
    cut=[0]+[(p>>i)&1 for i in range(5)]
    return p^sum((cut[a]^cut[b])<<j for j,(a,b) in enumerate(edges))

def apply(p,perm):
    return sum(((p>>j)&1)<<ids[tuple(sorted((perm[a],perm[b])))] for j,(a,b) in enumerate(edges))

def orbit_reps():
    cov={};reps=[]
    for p in range(0,1<<15,32):
        if p in cov:continue
        num=len(reps);reps.append(p)
        for perm in permutations(range(6)):
            q=norm(apply(p,perm))
            cov.setdefault(q,(num,perm))
    return reps,[cov[p] for p in range(0,1<<15,32)]

def certify(p):
    basis={};circuits=[];relations=[]
    def solve(v,w):
        for i in range(15):
            if v[i]==0:continue
            if i not in basis:return i,v,w
            u,t=basis[i];k=v[i]
            v=[(a-k*b)%3 for a,b in zip(v,u)]
            w=[(a-k*b)%3 for a,b in zip(w,t)]
        return -1,v,w
    for c,vs in circs:
        if (c&p).bit_count()%2:continue
        slot=len(circuits)
        if slot==15:break
        raw_w=[int(i==slot) for i in range(15)]
        i,v,w=solve([(c>>j)&1 for j in range(15)],raw_w)
        if i<0:continue
        k=v[i];basis[i]=[b*k%3 for b in v],[b*k%3 for b in w]
        circuits.append(vs)
    for e in range(15):
        i,v,w=solve([int(j==e) for j in range(15)],[0]*15)
        if i<0:relations.append((e,sum(((-x)%3)*3**j for j,x in enumerate(w))))
    assert len(relations)>=13
    return p,circuits,relations

def lst(elems):return '['+','.join(elems)+']'
def nums(ns):return lst(map(str,ns))
def pack(seq,bits):return sum(x<<(bits*i) for i,x in enumerate(seq))

reps,cover=orbit_reps()
certs=[certify(p) for p in reps]
out=base/'2026-11-28_EvenCliqueSix.lean'
template=(base/'2026-11-28_even_mod_template.in').read_text(encoding='utf-8')
cert_text=lst('⟨'+str(p)+','+lst(nums(v) for v in circuits)+','+lst(f'({e},{r})' for e,r in relations)+'⟩' for p,circuits,relations in certs)
cover_text=lst(str(j+(pack(perm,3)<<4)) for j,perm in cover)
assert len(reps)==16
out.write_text(template.replace('CERTIFICATE_DATA',cert_text).replace('SWITCHING_DATA',cover_text),encoding='utf-8')
print('generated',len(reps),'representatives',len(cover),'covered signatures',out.stat().st_size,'bytes')
