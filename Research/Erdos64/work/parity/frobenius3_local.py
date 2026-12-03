"""Linear constraints on dyadic-charge subgraphs of an abelian-by-C3 pole."""
import json
from pathlib import Path
from itertools import product
from collections import Counter
from math import prod
from integer_pole_cuts import basis
from nilpotent_local import graph6,LIB,bits,path_list
rot=((1,0),(0,1),(-1,-1))
def words(typ):
    j=json.loads(Path(__file__).with_name('nilpotent_'+typ+'_dyadic.json').read_text())
    chords=[tuple(e)for e in j['chords']]
    def path(P):
        out=[]
        for u,v in zip(P,P[1:]):
            e=tuple(sorted((u,v)))
            if e in chords:out.append((1 if u<v else -1)*(chords.index(e)+1))
        return out
    def circuit(P,u):
        k=P.index(u);c=P[k:]+P[:k]+[u];return path(c)
    opts=[]
    for row in j['certificates']:
        a,b,c=row['paths']
        if row['kind']=='theta':opts.append(('T',[path(a),path(b),path(c)]))
        else:opts.append(('B',[circuit(a,b[0]),path(b)+circuit(c,b[-1])+[-x for x in path(b)[::-1]]]))
    return len(chords),opts
def expr(w,sc):
    r=0;v=[0]*(2*len(sc))
    for t in w:
        i=abs(t)-1;s=1 if t>0 else -1;h=sc[i]
        a,b=rot[(r if s>0 else r-h)%3]
        v[2*i]+=s*a;v[2*i+1]+=s*b;r=(r+s*h)%3
    return r,v
def ideal(rows,d):
    Z=[]
    for j in rows:
        Z.extend([j,[x for a,b in zip(j[::2],j[1::2])for x in (-b,a-b)]])
    H=basis(Z,2*d)
    return 0 if len(H)<2*d else prod(v[i]for i,v in enumerate(H))
def run(typ):
    n,opts=words(typ);C=Counter();bad=[]
    for sc in product(range(3),repeat=n):
        if not any(sc):continue
        i=next(j for j in range(n)if sc[j])
        if sc[i]==2:continue # apply cyclotomic conjugation
        rows=[]
        for k,W in opts:
            z=[expr(w,sc) for w in W];ex=[a for a,b in z]
            if k=='T':
                if len(set(ex))==3:break
                if len(set(ex))==1:continue
                rep=next(h for h in set(ex)if ex.count(h)==2)
                p,q=[v for h,v in z if h==rep];row=[a-b for a,b in zip(p,q)]
            else:
                if all(ex):break
                if not any(ex):continue
                row=z[ex.index(0)][1]
            rows.append(row[:2*i]+row[2*i+2:])
        else:
            I=ideal(rows,n-1);v=I
            for p in [2,3]:
                while v and v%p==0:v//=p
            C[v]+=1
            if v!=1:bad.append((sc,I))
            continue
        C['excluded scalar']+=1
    print(typ,C,'bad',bad[:5],flush=True)
    return bad
if __name__=='__main__':
    import sys
    for k in sys.argv[1:]:run(k)
