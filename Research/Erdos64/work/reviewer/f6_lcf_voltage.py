"""Find cyclic Hamiltonian bases whose ring/chord weighted girth exceeds 32."""
from collections import defaultdict
from pathlib import Path
import argparse, json, math, random
from f6_bases import save
from f6_mark import HERE

S31=[145,-290,-34,292,-212,-145,-232,-70,34,-270,306,290,212,-175,232,-292,-306,70,175,270]

def prepare(chords):
    p=len(chords);pairs=[(u,(u+d)%p) for u,d in enumerate(chords) if u<(u+d)%p]
    g=[[] for _ in chords];base=[]
    def new(u,v,c,k):
        eid=len(base);base.append((u,v))
        g[u].append((v,c,eid,k,1));g[v].append((u,c,eid,k,-1))
    for u in range(p):new(u,(u+1)%p,2,0 if u==p-1 else -1)
    for k,(u,v) in enumerate(pairs,1):new(u,v,3,k)
    mins={};val=[0]*(len(pairs)+1)
    for root in range(p):
        def visit(u,prev,first,cost,length):
            for v,w,e,k,sign in g[u]:
                nc=cost+w
                if nc>32 or e==prev or v<root:continue
                if k>=0:val[k]+=sign
                if v==root and first>=0 and e!=first:
                    tup=tuple(val)
                    kf=min(tup,tuple(-z for z in tup))
                    mins[kf]=min(mins.get(kf,100),length+1)
                visit(v,e,e if first<0 else first,nc,length+1)
                if k>=0:val[k]-=sign
        visit(root,-1,-1,0,0)
    forms=sorted(mins)
    return pairs,forms,[max(1,16-mins[f])**3 for f in forms]

def search(t,pairs,forms,weights,restarts,steps,seed=84):
    rng=random.Random(seed);p=2*len(pairs)
    vals0=[(u+S31[u])//p for u,v in pairs]
    best=10**9;bestvals=None
    for restart in range(restarts):
        x=[v%t for v in vals0] if restart==0 else [rng.randrange(t) for _ in pairs]
        active=[(d[0]+sum(v*b for v,b in zip(x,d[1:])))%t for d in forms]
        incidence=[[(j,d[k]) for j,d in enumerate(forms) if d[k]] for k in range(1,len(x)+1)]
        bad={i for i,v in enumerate(active) if not v}
        for it in range(steps):
            weighted=sum(weights[j] for j in bad)
            if weighted<best:
                best=weighted;bestvals=x.copy()
                if best<5:print('progress',t,restart,it,best,flush=True)
            if not bad:
                return x,0
            chosen=rng.choice(tuple(bad));items=[]
            for k,c in enumerate(forms[chosen][1:]):
                if not c:continue
                hist=[0]*t
                for j,a in incidence[k]:
                    g=math.gcd(a,t);r=(-active[j])%t
                    if r%g:continue
                    unit=t//g;z=(r//g)*pow(a//g,-1,unit)%unit
                    for shift in range(z,t,unit):hist[shift]+=weights[j]
                for shift in range(1,t):
                    if (c*shift)%t:
                        items.append((hist[0]-hist[shift],rng.random(),k,shift))
            if not items:break
            _,_,k,shift=rng.choice(items) if rng.random()<0.06 else max(items)
            x[k]=(x[k]+shift)%t
            for j,a in incidence[k]:
                active[j]=(active[j]+a*shift)%t
                if active[j]:bad.discard(j)
                else:bad.add(j)
    print('close',t,best,flush=True)
    return bestvals,best

def main():
    a=argparse.ArgumentParser();a.add_argument('mods',type=int,nargs='+');a.add_argument('--restarts',type=int,default=2);a.add_argument('--steps',type=int,default=500);q=a.parse_args()
    pairs,forms,weights=prepare(S31);print('forms',len(forms),'pairs',pairs,flush=True)
    for t in q.mods:
        vals,missed=search(t,pairs,forms,weights,q.restarts,q.steps)
        if vals is None:continue
        p=2*len(pairs);n=p*t;es=[(i,(i+1)%n) for i in range(n)]
        for (u,v),b in zip(pairs,vals):
            es.extend((u+p*i,(v+p*(i+b))%n) for i in range(t))
        name=f'n{n}_nearweighted.g6' if missed else f'n{n}_weighted.g6';save(name,n,es)
        if missed:continue
        (HERE/f'f6_weighted_{n}.json').write_text(json.dumps(dict(base=name,order=15*n,pairs=pairs,voltages=vals,modulus=t,mark='predecessor'),indent=2)+'\n')
        print('WIN',n,vals,flush=True)

if __name__=='__main__':main()
