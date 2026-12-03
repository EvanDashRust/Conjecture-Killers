"""Physical four-rung rectangles in the two-row midpoint projection of each smoothing."""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import json,sys
from reciprocal_smooth import smooth


GROUP={1:0,2:0,5:1,6:1,4:2,7:2}


def inverse(p):
    out=[None]*len(p)
    for i,j in enumerate(p):out[j]=i
    return out


def two_row(d,graph):
    m=len(d['cols'])
    labels=d['xlabels']+d['ylabels']
    X=sorted(v for v in graph if v<m and GROUP[labels[v]]==0)
    C=sorted(v for v in graph if v<m and GROUP[labels[v]]==2)
    k=len(X)
    mps=[[None]*k for _ in range(3)]
    mids=[[None]*k for _ in range(3)]
    for v,vs in graph.items():
        if v<m:continue
        col=GROUP[labels[v]]
        x,=set(vs)&set(X)
        c,=set(vs)&set(C)
        mps[col][X.index(x)]=C.index(c)
        mids[col][X.index(x)]=v
    return X,C,mps,mids


def tests(d,graph):
    X,C,P,mids=two_row(d,graph)
    k=len(X); m=len(d['cols'])
    counts=Counter()
    witness=None
    for zero,one,two in permutations(range(3)):
        zi=inverse(P[zero])
        f=[zi[t] for t in P[one]];g=[zi[t] for t in P[two]]
        fi=inverse(f);gi=inverse(g)
        step=[list(range(k)),f,g];rev=[list(range(k)),fi,gi]
        size=4
        while 4*size<=2*k:
            for r0 in range(1,size-1):
                for rs,ss in product((1,-1),repeat=2):
                    r=rs*r0;s=ss*(size-1-r0)
                    target=((0,1) if r>0 else (1,0))*abs(r)
                    source=((1,0) if s>0 else (0,1))*abs(s)
                    colors=(2,)+target+(2,)+source+(2,)+tuple(reversed(target))+(2,)+tuple(reversed(source))
                    assert len(colors)==4*size
                    for start in range(k):
                        pos=start;path=[];used=set()
                        for i,c in enumerate(colors):
                            color=(zero,one,two)[c]
                            if i%2==0:
                                xn=pos;cn=P[color][pos];branch=X[xn];pos=step[c][pos]
                            else:
                                xn=rev[c][pos];cn=P[zero][pos];branch=C[cn];pos=xn
                            mid=mids[color][xn]
                            if branch in used or mid in used or mid-m not in d['cols'][X[xn]] or mid-m not in d['cols'][C[cn]]:
                                break
                            path.extend((branch,mid));used.update((branch,mid))
                        else:
                            if pos==start:
                                counts[len(path)]+=1
                                if witness is None or len(path)<len(witness):
                                    witness=path
            size*=2
    return dict(counts=dict(counts),witness=witness)


if __name__=='__main__':
    for arg in sys.argv[1:]:
        p=Path(arg); d=json.loads(p.read_text())
        res=[tests(d,g) for g in smooth(d)]
        print(p.name,'positive smoothings',sum(bool(r['counts']) for r in res),'spectra',sorted({k for r in res for k in r['counts']}),flush=True)
        p.with_name(p.stem+'_rectangles.json').write_text(json.dumps(res,separators=(',',':'))+'\n')
