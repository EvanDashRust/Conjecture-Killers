"""Find and independently check fixed-companion length gaps at all marked gates."""
from collections import deque,Counter
from itertools import combinations
from pathlib import Path
import gzip,hashlib,json,sys

def host(path):
    lines=Path(path).read_text().strip().rstrip('.').splitlines()
    adj=[tuple(map(int,l.rstrip(';').split(','))) for l in lines[1:]]
    assert all(len(set(ns))==3 and v not in ns and all(v in adj[x] for x in ns)
               for v,ns in enumerate(adj))
    return adj

def small_cuts(adj,edges):
    parent={0:0};order=[0]
    for x in order:
        for y in adj[x]:
            if y not in parent:parent[y]=x;order.append(y)
    assert len(order)==len(adj)
    norm=lambda x,y:tuple(sorted((x,y)))
    tree={norm(x,p) for x,p in parent.items() if x!=p}
    rows={e:0 for e in edges}
    for i,(x,y) in enumerate(sorted(set(edges)-tree)):
        bit=1<<i;rows[x,y]^=bit
        for v in (x,y):
            while v:
                u=parent[v];rows[norm(u,v)]^=bit;v=u
    cols=[rows[e] for e in edges]
    seen={0:[()]};cuts=set()
    for sz in (1,2):
        for ids in combinations(range(len(edges)),sz):
            sig=cols[ids[0]]^(cols[ids[1]] if sz==2 else 0)
            for old in seen.get(sig,[]):
                cut=tuple(sorted(set(ids)^set(old)))
                if cut:cuts.add(cut)
            seen.setdefault(sig,[]).append(ids)
    bad=[]
    for cut in cuts:
        removed={edges[i] for i in cut};todo=set(range(len(adj)));cyclic=0
        while todo:
            q=[todo.pop()];m=0
            for x in q:
                for y in adj[x]:
                    if norm(x,y) in removed:continue
                    m+=1
                    if y in todo:todo.remove(y);q.append(y)
            cyclic+=m//2>=len(q)
        if cyclic>=2:bad.append(cut)
    return len(cuts),bad

def distances(adj,s):
    d=[9999]*len(adj);d[s]=0;q=[s]
    for v in q:
        for u in adj[v]:
            if d[u]>d[v]+1:d[u]=d[v]+1;q.append(u)
    return d

def paths(adj,s,t,used,lim,d):
    if d[s]>lim:return
    p=[s]
    def visit(v,used,left):
        if v==t:
            yield tuple(p),used;return
        for u in adj[v]:
            if not (used>>u)&1 and d[u]<left:
                p.append(u)
                yield from visit(u,used|(1<<u),left-1)
                p.pop()
    yield from visit(s,used|(1<<s),lim)

def certify_source(adj,edges):
    g=999
    for x,y in edges:
        rest=[tuple(u for u in ns if not (v==x and u==y or v==y and u==x))
              for v,ns in enumerate(adj)]
        g=min(g,1+distances(rest,x)[y])
    cutcount,bad=small_cuts(adj,edges)
    assert not bad
    return g,cutcount

def witness(adj,gates,ds,L):
    aa,bb=gates
    for ai in (0,1):
        for bi in (0,1):
            a,x=aa[ai],aa[1-ai];b,y=bb[bi],bb[1-bi]
            for p,used in paths(adj,a,b,(1<<x)|(1<<y),L-ds[y][x],ds[b]):
                seen={}
                for q,_ in paths(adj,x,y,used&~((1<<x)|(1<<y)),L-len(p)+1,ds[y]):
                    v=len(q)
                    for w in (v-1,v+1,v-2,v+2):
                        if w in seen:return p,q,seen[w]
                    seen[v]=q
    return None

def main():
    name=sys.argv[1];out=Path(sys.argv[2]);adj=host(name)
    edges=[(i,j) for i,ns in enumerate(adj) for j in ns if i<j]
    girth,ncuts=certify_source(adj,edges)
    bins=Counter();certs=[];misses=[]
    caps=(12,16,20,24,28)
    for i,e in enumerate(edges):
        for j,f in enumerate(edges[:i]):
            if set(e)&set(f):continue
            rem={e,f}
            local=[tuple(u for u in ns if tuple(sorted((v,u))) not in rem) for v,ns in enumerate(adj)]
            ds={v:distances(local,v) for v in e+f}
            for k,(ga,gb) in enumerate(((e,f),((e[0],f[0]),(e[1],f[1])),
                                        ((e[0],f[1]),(e[1],f[0])))):
                for L in caps:
                    w=witness(local,(ga,gb),ds,L)
                    if w:break
                if not w:misses.append((i,j,k));continue
                p,q,z=w;bins[max(len(p)+len(q)-2,len(p)+len(z)-2)]+=1
                certs.append([i,j,k,p,q,z])
    with gzip.open(out,'wt',encoding='ascii') as fp:json.dump(certs,fp,separators=(',',':'))
    # Independent certificate predicates, including actual endpoint coverage.
    with gzip.open(out,'rt',encoding='ascii') as fp:data=json.load(fp)
    ids=set()
    for i,j,k,p,q,z in data:
        e,f=edges[i],edges[j];ga,gb=((e,f),((e[0],f[0]),(e[1],f[1])),
                                    ((e[0],f[1]),(e[1],f[0])))[k]
        assert (i,j,k) not in ids
        ids.add((i,j,k))
        assert 1<=abs(len(q)-len(z))<=2
        for path in (p,q,z):
            assert len(path)==len(set(path))
            assert all(v in adj[u] and tuple(sorted((u,v))) not in (e,f)
                       for u,v in zip(path,path[1:]))
        for rail in (q,z):
            assert not set(p)&set(rail)
            assert {p[0],rail[0]}==set(ga) and {p[-1],rail[-1]}==set(gb)
    print('source',name,'sha256',hashlib.sha256(Path(name).read_bytes()).hexdigest())
    print('order',len(adj),'girth',girth,'distinct cuts of sizes up to four',ncuts,'cyclic among them',0)
    print('gate cases',len(certs)+len(misses),'fixed-companion witnesses',len(certs),'misses',len(misses))
    print('max of two physical totals histogram',sorted(bins.items()))
    if misses:print('first unverified case',misses[0],'search cap',caps[-1])
if __name__=='__main__':main()
