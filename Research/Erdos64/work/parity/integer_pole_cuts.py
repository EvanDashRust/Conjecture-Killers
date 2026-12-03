"""Branch in Z^r, retaining torsion. A row basis represents actual identities.

Signed edge counts are never divided by a nonunit. A terminal branch factors
through a single-edge shift if its enforced relations contain the full kernel
of the corresponding integral coedge functional.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse,json
from abelian_pole_constraints import projected,walk_forms,ball_cycle
from pole_covers import graph6,LIB,wiring


def basis(rows,r):
    mat=[list(row) for row in rows if any(row)]
    k=0
    for j in range(r):
        i=next((i for i in range(k,len(mat)) if mat[i][j]),None)
        if i is None:continue
        mat[k],mat[i]=mat[i],mat[k]
        for i in range(k+1,len(mat)):
            while mat[i][j]:
                q=mat[k][j]//mat[i][j]
                mat[k],mat[i]=mat[i],[x-q*y for x,y in zip(mat[k],mat[i])]
        if mat[k][j]<0:mat[k]=[-x for x in mat[k]]
        for i in range(k):
            q=mat[i][j]//mat[k][j]
            mat[i]=[x-q*y for x,y in zip(mat[i],mat[k])]
        k+=1
    return tuple(tuple(a) for a in mat[:k])


@lru_cache(300000)
def rem(R,w):
    for b in R:
        j=next(i for i,y in enumerate(b) if y)
        d=w[j]//b[j]
        if d:w=tuple(x-d*y for x,y in zip(w,b))
    return w


def orientation(v):
    return min(v,tuple(-a for a in v))


def coedges(n,tree,chords):
    r=len(chords);kernels={}
    for e in tree+chords:
        h={0:0}
        for k in range(n):
            for a,b in tree:
                d=int(e==(a,b))
                if a in h:h[b]=h[a]+d
                elif b in h:h[a]=h[b]-d
        v=orientation(tuple(h[a]-h[b]+int((a,b)==e) for a,b in chords))
        if not any(v):continue
        j=next(j for j,a in enumerate(v) if abs(a)==1)
        ker=[tuple(int(i==k)-int(i==j)*v[k]*v[j] for i in range(r)) for k in range(r) if k!=j]
        kernels.setdefault(basis(ker,r),[]).append(e)
    return kernels


def run(name,witnessfiles,lazy=()):
    g=graph6(LIB[name]);tree,chords=wiring(g);r=len(chords);zero=(0,)*r
    co=coedges(len(g),tree,chords)
    def form(t,gaps):
        return orientation(t),tuple(sorted(set(map(orientation,gaps))))
    cons={}
    for L in (4,8,16):
        reps={};projected(g,chords,L,reps)
        for (t,gaps),walk in reps.items():cons.setdefault(form(t,gaps),walk)
    for f in witnessfiles:
        data=json.loads(f.read_text())
        assert data['name']==name and data['chords']==list(map(list,chords))
        for R,walk in data['extra_witnesses']:
            # External hints accelerate discovery. Accept only literal walks
            # of dyadic length with legitimate original edges.
            assert len(walk)>=4 and len(walk)&(len(walk)-1)==0
            assert all(g[v]>>u&1 for v,u in zip(walk,walk[1:]+walk[:1]))
            cons.setdefault(form(*walk_forms(walk,chords)),walk)
    reps=cons;cons=sorted(((t,gaps) for t,gaps in cons if t not in gaps and zero not in gaps),key=lambda x:(len(x[1]),x))
    seen=set();leaves=[];unknown=[];treecert=[]
    def visit(R):
        if R in seen:return
        seen.add(R)
        for K in co:
            if all(rem(R,w)==zero for w in K):
                leaves.append((R,co[K]));return
        best=None;q=None
        for t,gaps in cons:
            if rem(R,t)!=zero:continue
            ext={min(rem(R,w),rem(R,tuple(-x for x in w))) for w in gaps}
            if zero in ext:continue
            if best is None or len(best)>len(ext):best=ext;q=(t,gaps)
            if not best:break
        if best is None:
            lab={}
            for i,(u,v) in enumerate(chords):
                e=tuple(int(j==i) for j in range(r));lab[u,v]=e;lab[v,u]=tuple(-x for x in e)
            @lru_cache(None)
            def plus(x,y):return rem(R,tuple(a+b for a,b in zip(x,y)))
            for L in lazy:
                walk=ball_cycle(g,lab,zero,L,plus)
                if walk is None:continue
                q=form(*walk_forms(walk,chords));reps[q]=walk
                t,gaps=q;assert rem(R,t)==zero
                best={min(rem(R,w),rem(R,tuple(-x for x in w))) for w in gaps}
                assert zero not in best
                break
        if best is None:unknown.append(R);return
        treecert.append((R,reps[q]))
        for w in sorted(best):visit(basis((*R,w),r))
    visit(())
    return dict(name=name,chords=chords,visited=len(seen),constraints=len(cons),
                coedge_leaves=leaves,unknown=unknown,branches=treecert)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('name');ap.add_argument('out',type=Path);ap.add_argument('hints',nargs='*',type=Path);ap.add_argument('--lazy',nargs='*',type=int,default=[])
    a=ap.parse_args();d=run(a.name,a.hints,a.lazy);a.out.write_text(json.dumps(d));print(a.name,d['visited'],'coedge',len(d['coedge_leaves']),'unknown',len(d['unknown']),Counter(len(R) for R in d['unknown']))
