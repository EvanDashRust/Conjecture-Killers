"""Check the bounded mixed atom when all its internal links have weights 2,3.
The only data used for order-3 boundary halves are the archived small
dyadic-free 3-poles, augmented by a singleton with three exterior incidences.
For three or more odd links use every possible small cubic cap with one
edge removed, including a parallel cap expanded through a diamond.
"""
from itertools import combinations, product, permutations
from collections import Counter
from functools import lru_cache
import json
from blocks import graph6,cycles_paths,dyadic,HERE
from strip import crossing_witness
from complete import CardEnc,Solver


def caps(n):
    review=HERE.parent/'reviewer'
    ans=set()
    for line in (review/f'cub{n:02}.g6').read_text().splitlines():
        _,es=graph6(line)
        for i,pq in enumerate(es):
            ans.add((tuple(sorted(es[:i]+es[i+1:])),pq))
    for line in (review/f'cub{n+2:02}.g6').read_text().splitlines():
        _,es=graph6(line)
        adj=[set() for _ in range(n+2)]
        for a,b in es:adj[a].add(b);adj[b].add(a)
        for x,y in es:
            shared=sorted(adj[x]&adj[y])
            if len(shared)!=2 or shared[0] in adj[shared[1]]:continue
            keep=[i for i in range(n+2) if i not in (x,y)]
            reduced=[(keep.index(a),keep.index(b)) for a,b in es if a in keep and b in keep]
            pq=tuple(keep.index(t) for t in shared)
            ans.add((tuple(sorted(reduced+[pq])),pq))
    return sorted(ans)


def two():
    review=HERE.parent/'reviewer'
    sides=[(1,[],[0,0,0]),(3,[(0,1),(1,2),(0,2)],[0,1,2])]
    for n in (7,15):
        for line in (review/f'three_poles_{n}.g6').read_text().splitlines():
            _,es=graph6(line)
            degree=Counter(i for e in es for i in e)
            sides.append((n,es,[i for i in range(n) if degree[i]==2]))
    for i,(n,L,P) in enumerate(sides):
        for m,R,Q in sides[i:]:
            if n+m>16:continue
            for pp in set(permutations(P)):
                for qq in set(permutations(Q)):
                    odd=[(pp[k],n+qq[k]) for k in range(2)]
                    if odd[0]==odd[1]:continue
                    es=L+[(n+a,n+b) for a,b in R]+odd
                    yield n+m,tuple(es),(pp[2],n+qq[2]),(1<<(len(es)-1))|(1<<(len(es)-2))


def mixed():
    for n in (4,6,8,10):
        for es,pq in caps(n):
            allcuts=[]
            for X in range(1,1<<(n-1)):
                mask=sum(1<<i for i,(a,b) in enumerate(es) if ((X>>a)^(X>>b))&1)
                cap=mask.bit_count()+(((X>>pq[0])^(X>>pq[1]))&1)
                if cap<3:break
                a=mask.bit_count()
                if a>=3 and (3*n+18*a<=86 or (5*n-2)//2+a<=20):
                    allcuts.append(mask)
            else:
                for mask in allcuts:yield n,es,pq,mask


def local(n,es,pq,odd):
    adj={v:set() for v in range(n)}
    d=n
    for i,(a,b) in enumerate(es):
        w=2+((odd>>i)&1)
        r=[a,*range(d,d+w-1),b]
        d+=w-1
        for x,y in zip(r,r[1:]):
            adj.setdefault(x,set()).add(y)
            adj.setdefault(y,set()).add(x)
    marks=list(range(n,d))
    color={0:0}
    q=[0]
    for a in q:
        for b in adj[a]:
            if b in color:assert color[b]!=color[a]
            else:color[b]=color[a]^1;q.append(b)
    pairs=[(a,b) for a,b in combinations(marks,2) if color[a]==color[b] and not adj[a]&adj[b]]
    F=[]
    vmap={p:i+1 for i,p in enumerate(pairs)}
    for e,f in combinations(pairs,2):
        if set(e)&set(f) or crossing_witness(adj,e,f):
            F.append([-vmap[e],-vmap[f]])
    needed=(len(marks)-1)//2
    if len(pairs)<needed:return 'atom_budget',None
    c=CardEnc.atleast(list(vmap.values()),needed,top_id=len(pairs))
    F.extend(c.clauses)
    with Solver(name='cadical195',bootstrap_with=F) as sol:
        if not sol.solve():return 'atom_budget',None
        found=set(sol.get_model())
        return 'survives',[e for e in pairs if vmap[e] in found]


def main():
    cache={}
    stats=Counter()
    residual=[]
    survivors=[]
    for source,gen in [('two',two()),('many',mixed())]:
        for n,es,pq,odd in gen:
            circs=cache.get((n,es))
            if circs is None:
                circs=list(cycles_paths(n,es));cache[n,es]=circs
            if any(dyadic(2*c.bit_count()+(c&odd).bit_count()) for c in circs):
                stats[source+',crossing']+=1;continue
            # The internal test is invariant under labels; use direct labeled
            # checks here so no hidden isomorphism decision is necessary.
            status,w=local(n,es,pq,odd)
            rec=dict(n=n,edges=es,ports=pq,odd=odd,status=status)
            residual.append(rec)
            if w is not None:survivors.append(dict(rec,partial=w))
            stats[source+','+status]+=1
    print(dict(stats),'survivors',len(survivors),flush=True)
    (HERE/'atom_cases.json').write_text(json.dumps(dict(stats=stats,residual=residual,survivors=survivors),
             separators=(',',':'))+'\n')


if __name__=='__main__':main()
