"""Exhaust all quotient circuits and apply the exact length compensation test."""
import runpy,sys,random
from pathlib import Path
from collections import Counter
here=Path(__file__).resolve().parent
hx=runpy.run_path(str(here/'2026-11-29_hexagon_routing.py'));par=hx['par']

def compress(rows,x,p,drop):
    K={v:{} for v in par['bits'](x)}
    for j,row in enumerate(rows):
        b=[(u,i) for i,u in enumerate(row) if x>>u&1 and (j,i)!=(p,drop)]
        if b:
            assert len(b)==2
            (u,i),(v,k)=b
            assert v not in K[u];K[u][v]=(j,i,k);K[v][u]=(j,k,i)
    return K

def repair(rows,x,K,cy):
    t=len(rows)//2;m=2*t
    ports={};S=set(cy)
    edges=[]
    for u,v in zip(cy,cy[1:]+cy[:1]):
        j,i,k=K[u][v];h=j%t
        a=(2*i+3*(j//t))%6;b=(2*k+3*(j//t))%6
        ports.setdefault(h,[]).append((a,b))
        edges.extend([(u,m+6*h+a),(v,m+6*h+b)])
    single=0;conflicts=0
    for h,pair in ports.items():
        start=m+6*h
        def arc(a,d):
            return [(start+(a+i)%6,start+(a+i+1)%6) for i in range(d)]
        actual=[]
        for a,b in pair:
            if (b-a)%6!=2:a,b=b,a
            assert (b-a)%6==2
            actual+=arc(a,2)
        if len(pair)==1:single+=1
        else:
            pre={v for e in actual[:2] for v in e};post={v for e in actual[2:] for v in e}
            if pre&post:
                conflicts+=1;ends={v for e in pair for v in e}
                a=next(a for a in range(6) if {(a+i)%6 for i in range(4)}==ends)
                actual=arc((a+1)%6,1)+arc((a+3)%6,3)
        edges+=actual
    g={}
    for a,b in edges:g.setdefault(a,[]).append(b);g.setdefault(b,[]).append(a)
    assert all(len(z)==2 and z[0]!=z[1] for z in g.values())
    rings=[]
    while g:
        start=next(iter(g));u=start;prev=None;n=0
        while True:
            n+=1;a=g.pop(u);prev,u=u,next(v for v in a if v!=prev)
            if start==u:break
        rings.append(n)
    assert sum(rings)==4*len(cy) and len(rings)-1<=conflicts
    return single,conflicts,len(rings),rings

def run(t,seed):
    n=2*t;r=random.Random(seed)
    rows=[r.sample([(j+h)%n for h in (0,1,3)],3) for j in range(n)]
    mat=par['System']([sum(1<<v for v in row) for row in rows],n)
    lib=runpy.run_path(str(here/'2026-11-29_overlap_routing.py'));hist=Counter();detail=[]
    for p in [None,*range(n)]:
        base=mat.particular(0 if p is None else 1<<p)
        if base is None:continue
        for x in mat.coset(base):
            if not x:continue
            for drop in ([None] if p is None else [i for i,u in enumerate(rows[p]) if x>>u&1]):
                K=compress(rows,x,p,drop);counts=Counter()
                firstbad=None
                for C in lib['circuits'](K):
                    s,c,tau,lens=repair(rows,x,K,C);counts[(c>0,s>=tau-1)]+=1
                    if s<tau-1 and firstbad is None:firstbad=(C,s,c,tau,lens)
                hist[firstbad is None]+=1
                detail.append((x,p,drop,counts,firstbad))
    return hist,detail

if __name__=='__main__':
    for t,seed in ((5,158),(6,207)):
        h,ds=run(t,seed);print(t,seed,h)
        for x,p,d,c,f in ds:print(x,p,d,dict(c),f)
