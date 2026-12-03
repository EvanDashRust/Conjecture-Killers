"""Reconstruct the projected bipartite phase slices and the codimension obstructions."""
from collections import Counter
from pathlib import Path
import argparse,json,random
from mutual_realize import rank

HERE=Path(__file__).resolve().parent


def structure(cols,xlabels,ylabels):
    m=len(cols);N=2*m
    adj=[set(m+j for j in c) for c in cols]+[set(i for i,c in enumerate(cols) if j in c) for j in range(m)]
    gp=[0 if q in (1,2) else 1 if q in (5,6) else 2 if q in (4,7) else 3 for q in xlabels+ylabels]
    anchors={}
    for a in range(m):
        if gp[a]==0:
            b,=[w for w in adj[a] if gp[w]==0]
            anchors[a]=anchors[b]=a
    elig={}
    for a in range(N):
        h=[w for w in adj[a] if gp[w]==0]
        if gp[a] in (1,2) and len(h)==1:elig[a]=anchors[h[0]]
    return adj,gp,anchors,elig


def test(data):
    cols=data['cols'];m=len(cols)
    adj,gp,anchors,elig=structure(cols,data['xlabels'],data['ylabels'])
    phases=data['phases'][0]+data['phases'][1]
    assert all(phases[w]==phases[a] for w,a in anchors.items())
    assert all(phases[w]==phases[a] for w,a in elig.items())
    p=data['period']
    arcs=[(elig[y],elig[x]) for y in elig if y>=m for x in adj[y] if x in elig]
    assert all((phases[a]+1)%p==phases[b] for a,b in arcs)
    slices=[]
    for side in [0,1]:
        on=lambda v: (v>=m)==side
        for j in range(p):
            bs=[v for v in elig if on(v) and phases[v]==j]
            ps={v:set() for v in bs}
            for mid in set(anchors)|set(elig):
                if on(mid):continue
                hit=[v for v in adj[mid] if v in elig]
                if len(hit)==2 and hit[0] in ps:
                    a,b=hit
                    assert b in ps and gp[a]!=gp[b]
                    ps[a].add(b);ps[b].add(a)
            parts=[[a for a in bs if gp[a]==t] for t in [1,2]]
            vals=[]
            for u,v in (parts,parts[::-1]):
                regs=[a for a in u if len(ps[a])==3]
                V={b:i for i,b in enumerate(v)}
                masks=[sum(1<<V[b] for b in ps[a]) for a in regs]
                r=rank(masks)
                zero=sum(rank(masks+[1<<i])==r for i in range(len(v)))
                vals.append(dict(rows=len(v),branches=len(regs),rank=r,zero=zero))
            slices.append(dict(side=side,phase=j,parts=list(map(len,parts)),directions=vals))
    return slices


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('file',type=Path)
    args=ap.parse_args()
    for result in test(json.loads(args.file.read_text())):print(result)
