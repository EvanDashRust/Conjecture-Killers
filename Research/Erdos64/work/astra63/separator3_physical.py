"""Check the separator catalogue against actual graph histories and DFS on their unions."""
import json
from itertools import permutations, product, combinations
from functools import cache
from collections import Counter
from pathlib import Path
from time import monotonic

B=16
D={4,8,16}
FORBIDDEN=sum(1<<d for d in D)
LIMIT=(1<<(B+1))-1
def read_states():
    return [(tuple(d),tuple(m)) for d,m in json.loads(Path("separator3_states16.json").read_text())]
def relabel(s,perm):
    d,m=s
    return tuple(d[p] for p in perm),tuple(m[2*p+j] for p in perm for j in (0,1))
def signature(n,edges,check=True):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and b not in adj[a]
        adj[a].add(b);adj[b].add(a)
    if check:
        for start in range(n):
            def cyc(v,seen,depth):
                if depth in D and start in adj[v]: return True
                if depth==B: return False
                return any(cyc(w,seen|(1<<w),depth+1) for w in adj[v] if w>start and not(seen>>w&1))
            if cyc(start,1<<start,1): return None
    menus=[0]*6
    for i,j in combinations(range(3),2):
        k=3-i-j
        def walk(v,mask,length):
            if v==j:
                menus[2*k+((mask>>k)&1)]|=1<<length
            elif length<B:
                for w in adj[v]:
                    if not(mask>>w&1): walk(w,mask|(1<<w),length+1)
        walk(i,1<<i,0)
    return tuple(min(3,len(adj[v])) for v in range(3)),tuple(menus)
def construct(parts,slots,E,star):
    n=4 if star else 3
    graph=list(E)
    for (size,edges),ports in zip(parts,slots):
        ids=list(ports)+list(range(n,n+size-3));n+=size-3
        graph.extend((ids[a],ids[b]) for a,b in edges)
    return n,graph
def permits(s,actual):
    return all(x>=y for x,y in zip(s[0],actual[0])) and all(x&y==x for x,y in zip(s[1],actual[1]))
def dressed(rep,perm):
    n,edges=rep
    invert={p:q for q,p in enumerate(perm)}
    return n,[(invert.get(a,a),invert.get(b,b)) for a,b in edges]
@cache
def destroys(x,y):
    return any((x>>a&1) and (y>>(d-a)&1) for d in D for a in range(d+1))
def get_between(s,ports,a,b):
    k=next(i for i,x in enumerate(ports) if x not in (a,b))
    return s[1][2*k]|s[1][2*k+1]
@cache
def pair_fails(s,p,t,q):
    a,b=sorted(set(p)&set(q))
    return destroys(get_between(s,p,a,b),get_between(t,q,a,b))
@cache
def bad_edge(s,ports,a,b):
    if a not in ports or b not in ports:return False
    m=get_between(s,ports,a,b)
    return any(m>>(d-1)&1 for d in D)
def instances(options):
    options=tuple(options)
    same=((0,1,2),)*2
    for i,p in enumerate(options):
        for q in options[:i+1]:
            yield (p,q),same,(),False
    allslots=tuple(tuple(v for v in range(4) if v!=k) for k in range(3))
    # Symmetry fixes which outer vertices are omitted by active child slots.
    for size in range(4):
        slots=allslots[:size]
        for flags in product([False,True],repeat=3):
            E=tuple((i,3) for i,x in enumerate(flags) if x)
            opts=[[s for s in options if not any(bad_edge(s,p,*e) for e in E)] for p in slots]
            def step(i,old):
                if i==size:
                    # x must have degree three; each of the other three sites must be contacted.
                    degree=[sum(v in e for e in E) for v in range(4)]
                    for s,p in zip(old,slots):
                        for v,d in zip(p,s[0]):degree[v]+=d
                    if degree[3]>=3 and min(degree[:3])>=1: yield old,slots,E,True
                    return
                for q in opts[i]:
                    if all(not pair_fails(pstate,slots[j],q,slots[i]) for j,pstate in enumerate(old)):
                        yield from step(i+1,old+(q,))
            yield from step(0,())
def main():
    catalogue=read_states()
    oriented={relabel(s,p) for s in catalogue for p in permutations(range(3))}
    reps={}
    def insert(s,rep):
        for p in permutations(range(3)):
            t=relabel(s,p)
            if t in oriented and t not in reps:
                reps[t]=dressed(rep,p)
    # Construct each retained signature directly. A few auxiliary (dominated)
    # graphs may be necessary for materialization, though the closed test uses only the catalogue.
    for turn in range(12):
        prev=len(reps)
        for states,slots,E,star in instances(list(reps)):
            rep=construct([reps[s] for s in states],slots,E,star)
            actual=signature(*rep)
            if actual: insert(actual,rep)
        print("physical realization round",turn+1,len(reps),flush=True)
        if prev==len(reps) or len(reps)==len(oriented): break
    assert set(reps)==oriented,(len(reps),len(oriented))
    for s,rep in reps.items(): assert signature(*rep)==s
    rows=Counter()
    for states,slots,E,star in instances(list(reps)):
        rep=construct([reps[s] for s in states],slots,E,star)
        actual=signature(*rep)
        if actual is None:
            rows["direct DFS dyadic"]+=1
        else:
            assert any(permits(x,actual) for x in oriented),(actual,states,slots,E)
            rows["physical parent represented"]+=1
    for s in oriented:
        for flags in product([False,True],repeat=2):
            E=tuple((k,2) for k,x in enumerate(flags) if x)
            deg=[s[0][i]+sum(i in e for e in E) for i in range(3)]
            if min(deg[0],deg[1])<2 or deg[2]<3: continue
            assert signature(*construct([reps[s]],[(0,1,2)],E,False)) is None
            rows["edge-deleted root hits"]+=1
    print("physical certificate",dict(rows),flush=True)
    dest=[{"degree":s[0],"masks":s[1],"size":reps[s][0],"edges":reps[s][1]} for s in catalogue]
    Path("separator3_physical_states.json").write_text(json.dumps(dest,separators=(",",":"))+"\n")
if __name__=="__main__":
    main()
