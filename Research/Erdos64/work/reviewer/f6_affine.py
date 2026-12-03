"""Check constant-generator H15 markings in García's affine-group bases."""
from collections import Counter
from f6_mark import short_cycles,HERE
from f6_bases import save
import json

def run(p):
    for a in range(2,p):
        if len({pow(a,k,p) for k in range(p-1)})!=p-1:continue
        ai=pow(a,-1,p);n=p*(p-1)
        def index(u,v):return (u-1)*p+v
        adj=[]
        for u in range(1,p):
            for v in range(p):
                adj.append([index((-u)%p,v),index(u*a%p,(v+u)%p),index(u*ai%p,(v-u*ai)%p)])
        cs=short_cycles(adj,roots=[0])
        hist=Counter((len(c),sum(adj[u][0]==v for u,v in zip(c,c[-1:]+c[:-1]))) for c in cs)
        if min(map(len,cs))!=14:continue
        print(p,a,sorted(hist.items()),flush=True)
        if min(4*s+2*t for s,t in hist)>64:
            f=f'n{n}_agl_{a}.g6';save(f,n,[(v,w) for v,row in enumerate(adj) for w in row])
            choice=[sorted(ns).index(ns[1]) for ns in adj]
            cert=dict(base=f,indices=choice,order=15*n,multiplier=a,prime=p,cycle_counts_at_identity=[(s,t,k) for (s,t),k in sorted(hist.items())])
            (HERE/f'f6_agl_{p}_{a}.json').write_text(json.dumps(cert)+'\n')

if __name__=='__main__':run(37)
