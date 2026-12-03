"""Exact small block compositions with optional port identifications.

All long cycles are tested in a materialized simple graph. Bit k in a spectrum
indicates a simple terminal path of k edges.
"""
from collections import Counter
from itertools import permutations, combinations, product
from pathlib import Path

HERE = Path(__file__).parent

def code_graph(code):
    n = ord(code[0])-63
    adj = [set() for _ in range(n)]
    i = 0
    for b in range(n):
        for a in range(b):
            if (ord(code[1+i//6])-63) & (32>>(i%6)):
                adj[a].add(b)
                adj[b].add(a)
            i += 1
    return adj

def tag(adj):
    return tuple(tuple(sorted(row)) for row in adj)

def paths(adj,a,b,other=None):
    spectra = [0,0]
    def dfs(v,seen,k):
        if v == b:
            crossed = other is not None and bool(seen & (1 << other))
            spectra[crossed] |= 1 << k
            return
        for w in adj[v]:
            if (seen>>w)&1 == 0:
                dfs(w,seen | (1<<w),k+1)
    dfs(a,1<<a,0)
    return tuple(spectra)

def dyadic(adj):
    for start in range(len(adj)):
        def dfs(v,seen,path):
            if len(path) >= 4 and len(path)&(len(path)-1)==0 and start in adj[v]:
                return path
            for w in adj[v]:
                if w>start and (seen>>w)&1==0:
                    cyc=dfs(w,seen|1<<w,path+(w,))
                    if cyc: return cyc
        got = dfs(start,1<<start,(start,))
        if got: return got

def form(gadgets, joins):
    """Each join ((block,port), (block,port), offset) merges at zero."""
    starts=[0]
    for adj, ps in gadgets: starts.append(starts[-1]+len(adj))
    def label(x):
        i,p=x
        return starts[i]+gadgets[i][1][p]
    parents=list(range(starts[-1]))
    def root(i):
        while i!=parents[i]: i=parents[i]
        return i
    edges=[]
    for i,(adj,_) in enumerate(gadgets):
        edges += [(a+starts[i],b+starts[i]) for a,row in enumerate(adj) for b in row if a<b]
    for a,b,d in joins:
        if d: edges.append((label(a),label(b)))
        else: parents[root(label(a))]=root(label(b))
    ids={v:i for i,v in enumerate(sorted({root(v) for v in parents}))}
    adj=[set() for i in ids]
    for a,b in edges:
        a,b=ids[root(a)],ids[root(b)]
        if a==b or b in adj[a]: return None
        adj[a].add(b)
        adj[b].add(a)
    return adj

def signature(adj):
    ports=[v for v,nbr in enumerate(adj) if len(nbr)==2]
    assert len(ports)==3
    def value(a,b,c): return paths(adj,a,b,c)
    pairs={(a,b):value(a,b,next(c for c in ports if c!=a and c!=b))
           for a,b in combinations(ports,2)}
    def get(a,b):return pairs[min(a,b),max(a,b)]
    sig,p=min((tuple(get(a,b) for a,b in ((p[1],p[2]),(p[0],p[2]),(p[0],p[1]))),p)
              for p in permutations(ports))
    return sig,p

def bits(x):
    return [i for i in range(x.bit_length()) if x>>i&1]

def active_ports(adj):return tuple(i for i,row in enumerate(adj) if len(row)<3)

def seeds():
    result={}
    for s in (HERE/'blocks.g6').read_text().splitlines():
        deficit,code=s.split()
        if deficit!='3':continue
        adj=code_graph(code)
        sig,ps=signature(adj)
        result[sig]=(adj,ps)
    h7=next((adj,ps) for sig,(adj,ps) in result.items() if len(adj)==7 and
            len(set(x|y for x,y in sig))>1)
    adj,ps=h7
    notable=next(i for i in range(3) if min(bits(sum(paths(adj,ps[(i+1)%3],ps[(i+2)%3]))))==3)
    order=(ps[notable],ps[(notable+1)%3],ps[(notable+2)%3])
    h15=form([(adj,order),(adj,order),([set()],(0,0,0))],
             [((0,1),(1,1),1),((0,2),(2,0),1),((1,2),(2,1),1)])
    assert h15 and not dyadic(h15)
    sig,ps=signature(h15)
    result[sig]=(h15,ps)
    return result

def oriented(blocks):
    entries=[]
    singleton=([set()],(0,0,0))
    entries.append((singleton,1))
    for sig,(adj,ps) in blocks.items():
        seen=set()
        for p in permutations(ps):
            oriented_sig=tuple(paths(adj,p[(i+1)%3],p[(i+2)%3],p[i]) for i in range(3))
            if oriented_sig in seen:continue
            seen.add(oriented_sig)
            edges=oriented_sig[2]
            entries.append(((adj,p), edges[0]|edges[1]))
    return entries

def sumsets(x,y):
    return sumsets_by_bits(x,y)

def sumsets_by_bits(x,y):
    z=0
    while x:
        low=x & -x
        z |= y << (low.bit_length()-1)
        x ^= low
    return z

def has_dyadic(mask):
    n=4
    while n < mask.bit_length():
        if mask>>n & 1:return True
        n*=2
    return False

def triangle(blocks):
    entries=oriented(blocks)
    print('oriented states',len(entries),flush=True)
    counts=Counter()
    extra={}
    for i,j,k in product(range(len(entries)),repeat=3):
        if (j,k,i)<(i,j,k) or (k,i,j)<(i,j,k): continue
        triples=[entries[t] for t in (i,j,k)]
        models=[r[0] for r in triples]
        spectrum=sumsets(sumsets(triples[0][1],triples[1][1]),triples[2][1])
        for joins in product((0,1),repeat=3):
            counts['tested']+=1
            # If at most one input is a singleton, all selected sections of
            # any lap can only intersect at successive interfaces. Double
            # singletons also obey this unless simplification collapses to
            # a loop or duplicate edge, both rejected when materializing.
            if has_dyadic(spectrum<<sum(joins)): continue
            adj=form(models,[((b,1),((b+1)%3,0),joins[b]) for b in range(3)])
            if not adj or min(map(len,adj))<2: continue
            if dyadic(adj): continue
            ports=active_ports(adj)
            counts[len(ports)]+=1
            if len(ports)<3:
                print('WIN',len(adj),ports,tag(adj),flush=True)
                raise RuntimeError('one or two ports')
            if len(ports)==3:
                sig,p=signature(adj)
                if sig not in blocks and sig not in extra:
                    print('new',len(adj),[[bits(x),bits(y)] for x,y in sig],flush=True)
                    extra[sig]=(adj,p)
    print('triangle',counts,flush=True)
    return extra

if __name__=='__main__':
    blocks=seeds()
    print('seeds', [(len(a),[bits(x|y) for x,y in sig]) for sig,(a,p) in blocks.items()],flush=True)
    while extra:=triangle(blocks):blocks.update(extra)
