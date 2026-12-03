"""Independent min-sum cut optimizer and exhaustive simple-core circuit checker, stdlib."""
from collections import Counter
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def exact_optimum(n,edges):
    # Each factor maps binary assignments, little-endian in its scope, to #bad edges.
    factors=[(tuple(sorted(e)),[1,0,0,1],[1,1,1,1]) for e in edges]
    alive=set(range(n));width=0
    while alive:
        neighbors={v:set() for v in alive}
        for scope,_,_ in factors:
            for v in scope:neighbors[v].update(w for w in scope if w!=v)
        def key(v):
            ns=neighbors[v]
            fill=sum(1 for x in ns for y in ns if y>x and y not in neighbors[x])
            return fill,len(ns),v
        v=min(alive,key=key);scope=tuple(sorted(neighbors[v]));width=max(width,len(scope))
        combined=[0]*(2<<len(scope));ways=[1]*len(combined);order=(v,)+scope
        used=[f for f in factors if v in f[0]];factors=[f for f in factors if v not in f[0]]
        for sub,data,counts in used:
            # Fill projection values by doubling the already-known prefix table.
            lookup=[0]
            for x in order:
                delta=(1<<sub.index(x)) if x in sub else 0
                lookup+= [j|delta for j in lookup]
            for j,k in enumerate(lookup):combined[j]+=data[k];ways[j]*=counts[k]
        best=[];mult=[]
        for i in range(0,len(combined),2):
            b=min(combined[i],combined[i+1]);best.append(b)
            mult.append(sum(ways[j] for j in (i,i+1) if combined[j]==b))
        factors.append((scope,best,mult))
        alive.remove(v)
    import math
    return sum(t[0] for _,t,_ in factors),width,math.prod(c[0] for _,_,c in factors)


def count_core(routes):
    graph={x:{} for p in routes for x in (p[0],p[-1])}
    for p in routes:
        a,b=p[0],p[-1];assert a!=b and b not in graph[a]
        graph[a][b]=p;graph[b][a]=p[::-1]
    assert all(len(v)==3 for v in graph.values())
    hist=Counter();samples={};both=0
    for root in graph:
        def dfs(path,seen,weight,full):
            nonlocal both
            v=path[-1]
            for u,p in graph[v].items():
                if u==root and len(path)>=3 and path[1]<v:
                    w=weight+len(p)-1;s=len(path);hist[s,w]+=1
                    if w>=4 and not w&(w-1):
                        samples.setdefault(w,full+p[:-1])
                        if not s&(s-1):both+=1
                elif u>root and u not in seen:dfs(path+[u],seen|{u},weight+len(p)-1,full+p[:-1])
        dfs([root],{root},0,[])
    return hist,samples,both


if __name__=='__main__':
    data=json.loads((HERE/'crossing_kernel.json').read_text());es=data['edges'];n=len(data['color'])
    cost,width,number=exact_optimum(n,es);assert cost==data['mono']==8
    adj=[set() for _ in range(n)]
    for u,v in es:assert u!=v and v not in adj[u];adj[u].add(v);adj[v].add(u)
    assert all(len(ns)==3 for ns in adj)
    reached={0};queue=[0]
    while queue:
        for w in adj[queue.pop()]-reached:reached.add(w);queue.append(w)
    assert len(reached)==n
    small=Counter()
    for root in range(n):
        def short(seq):
            if len(seq)>=3 and seq[-1] in adj[root] and seq[1]<seq[-1]:small[len(seq)]+=1
            if len(seq)<8:
                for v in adj[seq[-1]]:
                    if v>root and v not in seq:short(seq+[v])
        short([root])
    assert small[7] and all(small[k]==0 for k in (3,4,5,6,8))
    print('physical graph connected, cubic; exact simple cycles through length 8',dict(small))
    col=data['color'];cross={tuple(sorted((u,v))) for u,v in es if col[u]!=col[v]}
    certified=[tuple(sorted((v,w))) for p in data['routes'] for v,w in zip(p,p[1:])]
    assert set(certified)==cross and len(certified)==len(cross)
    h,samples,both=count_core(data['routes']);assert sum(h.values())==20693 and both==0
    for w,cyc in samples.items():assert len(cyc)==len(set(cyc))==w and all(b in adj[a] for a,b in zip(cyc,cyc[1:]+cyc[:1]))
    targets=sorted({s for s,w in h if s>=4 and not s&(s-1)})
    print(f'independent optimum={cost}, optimal labeled colorings={number}, elimination width={width}, all {sum(h.values())} core cycles verified')
    print('complete dyadic core spectra',{s:{w:c for (k,w),c in sorted(h.items()) if k==s} for s in targets},'joint dyadic',both)
    print('physical dyadics in crossing subgraph',sorted(samples))
    (HERE/'crossing_kernel_spectra.json').write_text(json.dumps({'histogram':{f'{s},{w}':c for (s,w),c in sorted(h.items())},'physical_dyadics':samples},indent=1)+'\n')
    proof=json.loads((HERE/'optimum_cuts_result.json').read_text());covered=set();spectra=[]
    edge_set={tuple(sorted(e)) for e in es}
    for k in range(11):
        rot=lambda i:11*(i//11)+(i+k)%11
        assert {tuple(sorted((rot(a),rot(b)))) for a,b in es}==edge_set
    for rep in proof['representatives']:
        for k in range(11):
            c=tuple(rep[11*(i//11)+(i+k)%11] for i in range(n))
            for v in (c,tuple(not b for b in c)):
                assert sum(v[i]==v[j] for i,j in es)==cost
                covered.add(v)
        cross=[{j for j in row if rep[j]!=rep[i]} for i,row in enumerate(adj)]
        branches={i for i,row in enumerate(cross) if len(row)==3};R=[]
        for a in sorted(branches):
            for b in cross[a]:
                path=[a,b]
                while path[-1] not in branches:path.append(next(iter(cross[path[-1]]-{path[-2]})))
                if path[0]<path[-1]:R.append(path)
        hh,ss,bb=count_core(R);assert bb==0
        spectra.append({'total_core_cycles':sum(hh.values()),'core_dyadics':sum(c for (l,w),c in hh.items() if l>=4 and not l&(l-1)),
                        'physical_dyadic_lengths':sorted(ss),'joint_dyadics':bb})
    assert len(covered)==number==44
    print('orbit representatives cover all optimal colorings by independent count;',spectra)
    (HERE/'all_optimum_spectra.json').write_text(json.dumps(spectra,indent=1)+'\n')
