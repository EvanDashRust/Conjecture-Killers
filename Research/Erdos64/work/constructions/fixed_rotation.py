"""Find a clean min-3 subgraph in concrete structured rotation systems by lazy SAT."""
from itertools import combinations,permutations
import sys,random,json
from collections import Counter
from rotation_incremental import Solver,HERE


def turned(order,h,dyadic):
    n=len(order)
    for root in range(n):
        def visit(v,p):
            if len(p)==1:cand=h[v]
            else:
                loc=order[v].index(p[-2])
                cand=tuple(w for w in (order[v][(loc-1)%5],order[v][(loc+1)%5])if w in h[v])
            if root in cand and len(p)>=3 and p[1]<v and (not dyadic or len(p)&(len(p)-1)==0):
                if (order[root].index(p[1])-order[root].index(v))%5 in (1,4):yield p
            for w in cand:
                if w>root and w not in p:yield from visit(w,p+(w,))
        yield from visit(root,(root,))


def solve(order,dyadic,lim=10000):
    n=len(order);g=[set(row)for row in order]
    edges=[(u,v)for u in range(n)for v in sorted(g[u])if u<v]
    lookup={e:j+1 for j,e in enumerate(edges)}
    sat=Solver(name='cadical195');clauses=[[i+1 for i in range(len(edges))]]
    for u in range(n):
        incident=[lookup[tuple(sorted((u,v)))]for v in g[u]]
        for a in incident:
            for b in incident:
                if a!=b:clauses.append([-a]+[e for e in incident if e not in(a,b)])
    for clause in clauses:sat.add_clause(clause)
    def graph(es):
        h=[set()for _ in g]
        for e in es:
            u,v=edges[e-1];h[u].add(v);h[v].add(u)
        return h
    def core(es):
        while True:
            h=graph(es);ret={e for e in es if all(len(h[v])>=3 for v in edges[e-1])}
            if ret==es:return es
            es=ret
    for k in range(lim):
        if not sat.solve():
            sat.delete();return 'obstruction',k,None,clauses
        es={v for v in sat.get_model()if v>0}
        for e in list(es):
            small=core(es-{e})
            if small:es=small
        h=graph(es);got=False
        for c in turned(order,h,dyadic):
            cl=[-lookup[tuple(sorted((v,c[j-1])))]for j,v in enumerate(c)]
            sat.add_clause(cl);clauses.append(cl);got=True
        if not got:
            sat.delete();return 'clean',k,h,clauses
    sat.delete();return 'unknown',lim,None,clauses


def cayley(spec):
    if spec=='plane4':
        ds=(0,1,4,14,16);k=21
        return [[k+(v+d)%k for d in ds]for v in range(k)]+[
            [(v-d)%k for d in ds]for v in range(k)]
    if spec=='s4':
        group=list(permutations(range(4)));index={g:i for i,g in enumerate(group)}
        gens=[tuple(b if v==a else a if v==b else v for v in range(4))for a,b in list(combinations(range(4),2))[:5]]
        return [[index[tuple(g[h[i]]for i in range(4))]for h in gens]for g in group]
    if spec.startswith('cube'):
        d=int(spec[-1]);n=1<<d
        gens=list(1<<i for i in range(d));gens.extend(i for i in range(1,n)if i not in gens and len(gens)<5)
        return [[v^g for g in gens]for v in range(n)]
    if spec.startswith('cir'):
        n=int(spec[3:]);return [[(v+d)%n for d in (1,-1,2,-2,n//2)]for v in range(n)]
    if spec.startswith('grid'):
        a,b=map(int,spec[4:].split('x'))
        key=lambda x,y,z:2*(b*(x%a)+(y%b))+z
        return [[key(x+1,y,z),key(x-1,y,z),key(x,y+1,z),key(x,y-1,z),key(x,y,1-z)]
                for x in range(a)for y in range(b)for z in range(2)]
    if spec.startswith('prism'):
        a=int(spec[5:]);return [[4*((x+1)%a)+v,4*((x-1)%a)+v]+[4*x+w for w in range(4)if w!=v]
                               for x in range(a)for v in range(4)]
    raise ValueError(spec)


def run(spec,mode):
    base=cayley(spec);rng=random.Random(80764);perms=[(0,)+p for p in permutations(range(1,5))if p[0]<p[-1]]
    tests=[[[row[i]for i in p]for row in base]for p in perms]
    tests.extend([[[row[i]for i in (p if v%2 else q)]for v,row in enumerate(base)]
                  for p in perms for q in perms if p<q])
    for _ in range(45):tests.append([rng.sample(row,5)for row in base])
    stats=Counter();maximum=0
    for k,order in enumerate(tests):
        res,rounds,h,clauses=solve(order,mode=='dyadic');stats[res]+=1;maximum=max(maximum,rounds)
        if res=='obstruction':
            out=HERE/f'rotation_{spec}_{mode}_{k}.json';out.write_text(json.dumps(order))
            print('OBSTRUCTION',spec,mode,k,rounds,flush=True);return
        if k%12==0:print(k,res,rounds,maximum,flush=True)
    print('finished',spec,mode,dict(stats),'worst rounds',maximum,flush=True)


if __name__=='__main__':run(sys.argv[1],sys.argv[2])
