"""Exact cycle-by-cycle audit of branch/midpoint collisions and rerouting in support polygons."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import runpy,sys,json

here=Path(__file__).resolve().parent
par=runpy.run_path(str(here.parent/'parity'/'parity_search.py'));bits=par['bits']

def routes(adj):
    mat=par['System'](adj,len(adj))
    for root in [None,*range(len(adj))]:
        base=mat.particular(0 if root is None else 1<<root)
        if base is None:continue
        for S in mat.coset(base):
            if not S:continue
            cand=[None] if root is None else list(bits(adj[root]&S))
            for omit in cand:
                K={x:{} for x in bits(S)}
                for m,ng in enumerate(adj):
                    seen=list(bits(ng&S))
                    if m==root:seen.remove(omit)
                    if len(seen)==2:
                        x,y=seen;assert x!=y and y not in K[x]
                        K[x][y]=m;K[y][x]=m
                    else:assert not seen
                rings=[];covered=set()
                for x in bits(S):
                    if x in covered or not adj[x]&S:continue
                    roll=[x];vis={x}
                    while True:
                        cand2=[v for v in bits(adj[roll[-1]]&S) if v not in vis]
                        if not cand2:break
                        z=cand2[0];roll.append(z);vis.add(z)
                    assert adj[roll[-1]]>>x&1;assert len(roll)>=3
                    rings.append(roll);covered.update(vis)
                yield S,root,omit,K,rings

def dyadic(n):return n>=4 and n&(n-1)==0

def circuits(K):
    for L in (4,8,16,32,64):
        if L>len(K):break
        for s in K:
            path=[s]
            def dfs(v,seen):
                if len(path)==L:
                    if v in K[s] and path[1]<v:yield tuple(path)
                    return
                for w in K[v]:
                    if w>s and not seen>>w&1:
                        path.append(w);yield from dfs(w,seen|(1<<w));path.pop()
            yield from dfs(s,1<<s)

def local_repair(adj,S,K,rings,cy):
    mids=[K[x][y] for x,y in zip(cy,cy[1:]+cy[:1])]
    if not set(mids)&set(cy):return True
    out=[(x,y,z) for x,y,z in zip(cy,mids,cy[1:]+cy[:1]) if not S>>y&1]
    if not out:return any(cy[0] in r and dyadic(len(r)) for r in rings)
    base=[(x,y) for a,b,c in out for x,y in ((a,b),(b,c))]
    ports={v for e in base for v in e if S>>v&1}
    choices=[]
    for ring in rings:
        hits=[i for i,x in enumerate(ring) if x in ports]
        if not hits:continue
        assert len(hits)%2==0
        arcs=[]
        for i,j in zip(hits,hits[1:]+hits[:1]):
            if j<=i:j+=len(ring)
            arcs.append([(ring[d%len(ring)],ring[(d+1)%len(ring)]) for d in range(i,j)])
        choices.append(([e for a in arcs[::2] for e in a],[e for a in arcs[1::2] for e in a]))
    for pattern in product(*choices):
        g={}
        for x,y in base+[e for q in pattern for e in q]:
            assert adj[x]>>y&1
            g.setdefault(x,[]).append(y);g.setdefault(y,[]).append(x)
        assert all(len(nei)==2 and nei[0]!=nei[1] for nei in g.values())
        while g:
            x=next(iter(g));s=x;prev=None;length=0
            while True:
                nei=g.pop(x);prev,x=x,next(q for q in nei if q!=prev);length+=1
                if x==s:break
            if dyadic(length):return True
    # Final exact audit allows dropping any subset of the prescribed external connectors:
    # enumerate all simple dyadic cycles in the union of those connectors and all
    # support polygons met by the quotient circuit.
    G={}
    es=base.copy()
    for ring in rings:
        if set(ring)&set(cy):
            es.extend(zip(ring,ring[1:]+ring[:1]))
    for x,y in es:
        G.setdefault(x,set()).add(y);G.setdefault(y,set()).add(x)
    return next(circuits(G),None) is not None

def analyze(adj):
    histogram=Counter();result=[]
    for S,root,omit,K,rings in routes(adj):
        # Separately cache symmetries of labelled supports at the report stage.
        for m,cy in enumerate(circuits(K)):
            if not local_repair(adj,S,K,rings,cy):
                histogram[len(cy)]+=1;break
        else:
            result.append(dict(s=list(bits(S)),root=root,omit=omit,rings=rings))
    return dict(failed=dict(histogram),safe=len(result),example=result[:1])

if __name__=='__main__':
    for loc in sys.argv[1:]:
        g=par['graph6'](Path(loc).read_text().strip());out=analyze(g)
        print(loc,json.dumps(out),flush=True)
