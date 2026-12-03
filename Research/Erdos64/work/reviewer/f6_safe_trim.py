"""Greedy safe suppression of chord pairs in a marked Hamiltonian cubic base."""
from collections import Counter
from f6_mark import HERE,read_g6
from f6_bases import save
from heapq import heappop,heappush
import json,random,sys

def solve(seed):
    rng=random.Random(seed);base=read_g6(HERE/'n620_k3_g15.g6')
    ring=list(range(len(base)))
    mate={u:next(v for v in row if (v-u)%620 not in (1,619)) for u,row in enumerate(base)}
    # 0 marks the preceding ring edge, 1 the succeeding ring edge, 2 the matching edge.
    mark={v:0 for v in ring}
    def maps():
        around={v:[ring[i-1], ring[(i+1)%len(ring)],mate[v]] for i,v in enumerate(ring)}
        def arm(v,u):return 1 if around[v][mark[v]]==u else 3
        weights={v:{u:arm(v,u)+arm(u,v) for u in row} for v,row in around.items()}
        return around,weights,arm
    def pathcost(w,source,target,cut,limit):
        dist={source:0};q=[(0,source)]
        while q:
            d,u=heappop(q)
            if dist[u]!=d:continue
            if d>=limit:break
            if u==target:return d
            for v,add in w[u].items():
                if v in cut or (u==source and v==target):continue
                nd=d+add
                if nd<dist.get(v,limit):dist[v]=nd;heappush(q,(nd,v))
        return limit
    def reorient():
        around,w,arm=maps()
        order=ring.copy();rng.shuffle(order)
        for v in order:
            ns=around[v];pairs=[]
            for j,u in enumerate(ns):
                for k in range(j):
                    t=ns[k]
                    if t in w[u]:dist=w[u][t]
                    else:dist=pathcost(w,u,t,{v},78)
                    pairs.append((j,k,dist+arm(u,v)+arm(t,v)))
            def score(i):
                values=[d+(1 if i==j else 3)+(1 if i==k else 3) for j,k,d in pairs]
                return min(values),sum(min(72,x) for x in values),rng.random()
            new=max(range(3),key=score);assert score(new)[0]>64
            mark[v]=new
            for u in ns:w[v][u]=w[u][v]=arm(v,u)+arm(u,v)
    failures=0
    while failures<15:
        around,w,arm=maps();best=None
        for u in ring:
            v=mate[u]
            if u>v:continue
            pairs=[(around[s][0],around[s][1],s) for s in (u,v)]
            if any(b in w[a] for a,b,_ in pairs) or len({a for pair in pairs for a in pair[:2]})<4:continue
            for a,b,s in pairs:w[a][b]=w[b][a]=arm(a,s)+arm(b,s)
            vals=[]
            for a,b,s in pairs:
                c=w[a][b];cost=c+pathcost(w,a,b,{u,v},72-c)
                vals.append(cost)
                if cost<65:break
            for a,b,s in pairs:del w[a][b],w[b][a]
            if min(vals)<65:continue
            opt=(min(vals),sum(vals),rng.random(),u,v)
            if best is None or opt>best:best=opt
        if best:
            _,_,_,u,v=best;ring.remove(u);ring.remove(v);failures=0
            n=len(ring);ix={v:i for i,v in enumerate(ring)}
            es=[(i,(i+1)%n) for i in range(n)]+[(i,ix[mate[v]]) for i,v in enumerate(ring)]
            f=f'n{n}_safetrim_{seed}.g6';save(f,n,es);a=read_g6(HERE/f);directions=maps()[0]
            indices=[a[i].index(ix[directions[v][mark[v]]]) for i,v in enumerate(ring)]
            z=dict(base=f,indices=indices,order=n*15,remaining=ring)
            (HERE/f'f6_safetrim_{seed}.json').write_text(json.dumps(z,indent=2)+'\n')
            print(n,n*15,flush=True)
        else:
            reorient();failures+=1
if __name__=='__main__':solve(int(sys.argv[1]))
