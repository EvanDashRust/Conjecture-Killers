"""Direct graph enumeration for triangle-free treewidth-five rooted pieces.

All edges between current bag vertices are delayed until one endpoint is
forgotten. The initial graph and all stored partial graphs have a six-slot
bag with no edges inside. Enumerate materialized graphs, not path summaries.
"""
from itertools import combinations,permutations,product
from functools import cache
from time import perf_counter
from verify_treewidth_three import contains_cycle


def enumerate_pieces(n,targets,state_limit=None,seconds=None):
    vertices=tuple(range(n));orders=list(permutations(vertices));t=perf_counter()
    pairs=list(combinations(vertices,2));limit=max(targets)
    @cache
    def paths(g):
        lengths={e:0 for e in pairs}
        for a in vertices:
            def dfs(v,seen,d):
                if d>=limit-1:return
                for w in g[v]:
                    if w in seen:continue
                    if w<n:
                        if w>a:lengths[a,w]|=1<<(d+1)
                    else:dfs(w,seen|{w},d+1)
            dfs(a,{a},0)
        present=blocked=0
        for j,e in enumerate(pairs):
            mask=lengths[e];present|=mask<<(j*limit)
            for d in range(1,limit):
                if mask>>d&1:
                    for c in targets:
                        if c>d:blocked|=1<<(j*limit+c-d)
        return present,blocked
    def canon(g):
        colors=tuple((i<n,len(row))for i,row in enumerate(g))
        while True:
            distinct=sorted(set(colors));lut={c:i for i,c in enumerate(distinct)}
            ids=tuple(lut[c]for c in colors)
            col=tuple((ids[i],tuple(sorted(ids[v]for v in row)))for i,row in enumerate(g))
            if len(set(col))==len(distinct):break
            colors=col
        cells=[tuple(i for i,v in enumerate(ids)if v==c)for c in range(len(distinct))]
        choices=[]
        for cell in cells:
            twin=all((g[v]-{u})==(g[u]-{v}) for v in cell for u in cell)
            choices.append([cell] if twin else permutations(cell))
        best=None;bestorder=None
        for parts in product(*choices):
            order=tuple(v for part in parts for v in part)
            order=tuple(v for v in order if v<n)+tuple(v for v in order if v>=n)
            inverse={v:i for i,v in enumerate(order)}
            rows=tuple(sum(1<<inverse[w]for w in g[v])for v in order)
            if best is None or rows<best:best=rows;bestorder=order
        return best
    def reorder(g,first):
        order=tuple(first)+tuple(v for v in range(len(g))if v not in first)
        inv={v:i for i,v in enumerate(order)}
        return tuple(frozenset(inv[w]for w in g[v])for v in order)
    states=[];ids={};graphs=[];versions={};factors=[];stored_factors=set();joins=0
    def store(g):
        key=canon(g)
        if key not in ids:
            ids[key]=len(states);states.append(key)
            graphs.append(tuple(frozenset(w for w in range(len(key))if bits>>w&1)for bits in key))
        return ids[key]
    def join(i,j):
        nonlocal joins
        left=graphs[i];offset=len(left)-n
        if j not in versions:
            distinct=set(reorder(graphs[j],order)for order in orders)
            versions[j]=[(paths(h)[0],h)for h in distinct]
        forbid=paths(left)[1]
        for present,right in versions[j]:
            joins+=1
            if forbid & present:continue
            def remap(v):return v if v<n else v+offset
            rows=[set(r) for r in left]+[set()for r in right[n:]]
            for u,row in enumerate(right):
                rows[remap(u)].update(remap(v)for v in row)
            if not any(contains_cycle(rows,d)for d in targets):store(rows)
    store([set()for _ in vertices])
    for i,key in enumerate(states):
        g=graphs[i]
        if i and all(len(row)==0 or len(row)>=3 for row in g[:n]):
            raise AssertionError(('completed',g))
        for x in vertices:
            others=[v for v in vertices if v!=x]
            for k in range(max(0,3-len(g[x])),len(others)+1):
                for ns in combinations(others,k):
                    h=[set(row)for row in g]+[set()]
                    for y in ns:h[x].add(y);h[y].add(x)
                    if any(contains_cycle(h,d)for d in targets):continue
                    slots=list(vertices);slots[x]=len(g)
                    j=store(reorder(h,slots))
                    if j not in stored_factors:
                        stored_factors.add(j);factors.append(j)
                        for earlier in range(1,i):join(earlier,j)
        if i:
            for j in factors:join(i,j)
        if i%20==0 or i+1==len(states):
            print(i+1,len(states),len(factors),joins,round(perf_counter()-t,2),flush=True)
        if ((state_limit is not None and len(states)>state_limit) or
            (seconds is not None and perf_counter()-t>seconds)):
            print('BUDGET LIMITED',flush=True);return
    maxima={}
    for g in graphs:
        terms=sum(bool(row)for row in g[:n])
        maxima[terms]=max(maxima.get(terms,0),sum(bool(row)for row in g))
    print('COMPLETE',len(states),len(factors),'maxima',sorted(maxima.items()),flush=True)


if __name__=='__main__':
    import sys
    opts={arg.split('=')[0]:int(arg.split('=')[1])for arg in sys.argv[1:]if arg.startswith('--')}
    targets=tuple(int(arg)for arg in sys.argv[1:]if not arg.startswith('--'))
    enumerate_pieces(opts.get('--bag',6),targets,opts.get('--states'),opts.get('--seconds'))
