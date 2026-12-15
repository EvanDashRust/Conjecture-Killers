"""Three-vertex boundary grammars at fixed forbidden lengths. Finite rounds by default."""
from itertools import combinations,permutations,product
from functools import cache
from collections import Counter
from time import monotonic
from argparse import ArgumentParser

# The six coordinates are pair omitting vertex k, respectively avoiding/visiting k.
PERMS=list(permutations(range(3)))
ZERO=((0,0,0),(0,)*6)
D=32
def norm(state):
    return min(orient(state))
@cache
def orient(state):
    deg,menus=state
    return tuple(set((tuple(deg[p] for p in perm),tuple(menus[2*p+z] for p in perm for z in (0,1))) for perm in PERMS))
@cache
def plus(a,b):
    limit=(1<<(D+1))-1
    ans=0
    while a:
        bit=a&-a
        ans|=b<<(bit.bit_length()-1)
        a-=bit
    return ans&limit
def dominates(a,b):
    return all(x>=y for x,y in zip(a[0],b[0])) and all(x&y==x for x,y in zip(a[1],b[1]))
@cache
def templates(slots,edges):
    # Enumerate only physical contact traces. A child can occur once.
    segments=[[] for _ in range(4)]
    for idx,ports in enumerate(slots):
        for k,w in enumerate(ports):
            u,v=[a for a in ports if a!=w]
            for via in (0,1):
                for x,y in [(u,v),(v,u)]:
                    segments[x].append((y,(1<<w) if via else 0,idx,2*k+via))
    for j,(u,v) in enumerate(edges):
        for x,y in [(u,v),(v,u)]:
            segments[x].append((y,0,len(slots)+j,-1))
    intern=set()
    outer=set()
    def walk(s,x,sites,parts,turns,ec):
        for y,between,idx,k in segments[x]:
            if (parts>>idx)&1 or sites&between:
                continue
            nt=turns if k<0 else turns+((idx,k),)
            ne=ec+(k<0)
            if y==s:
                if parts:
                    intern.add((ne,tuple(sorted(nt))))
                continue
            if sites>>y&1:
                continue
            ns=sites|between|(1<<y)
            if s<y<3:
                missing=3-s-y
                outer.add((2*missing+int(bool(ns&(1<<missing))),ne,tuple(sorted(nt))))
            walk(s,y,ns,parts|(1<<idx),nt,ne)
    for s in range(4):
        walk(s,s,1<<s,0,(),0)
    return sorted(intern,key=lambda t:len(t[1])),sorted(outer)
def derive(slots,states,edges,forget=True):
    deg=[0]*4
    for ports,s in zip(slots,states):
        for u,x in zip(ports,s[0]):
            deg[u]+=x
    for u,v in edges:
        deg[u]+=1
        deg[v]+=1
    if (forget and deg[3]<3) or min(deg[:3])<1:
        return
    intern,ext=templates(slots,edges)
    M=[s[1] for s in states]
    def value(e,t):
        v=1<<e
        for idx,k in t:
            v=plus(v,M[idx][k])
            if not v:
                break
        return v
    bad=sum(1<<d for d in (4,8,16,32,64,128) if d<=D)
    if any(value(e,t)&bad for e,t in intern):
        return
    out=[0]*6
    for p,e,t in ext:
        out[p]|=value(e,t)
    return norm((tuple(min(3,x) for x in deg[:3]),tuple(out)))

def run(rounds,cap):
    bare_slots=tuple(tuple(sorted(set(range(4))-{i})) for i in range(3))
    pool=set()
    for r in range(1,rounds+1):
        kept=set(pool)
        options=sorted({p for s in pool for p in orient(s)})
        start=monotonic()
        visits=0
        def keep(s):
            if s is None: return
            if s in kept: return
            if any(dominates(p,s) for q in kept for p in orient(q)): return
            kept.difference_update([q for q in kept if any(dominates(p,q) for p in orient(s))])
            kept.add(s)
        for n in range(4):
            # Fix active slot set up to global root relabeling; orientations are free.
            slots=bare_slots[:n]
            for mask in range(8):
                edges=tuple((j,3) for j in range(3) if mask>>j&1)
                if n==0 and mask!=7: continue
                for a in product(options,repeat=n):
                    visits+=1
                    if visits>cap: print("visit limit",r,visits,"interim",len(kept),flush=True);return kept
                    keep(derive(slots,a,edges))
        for p,q in combinations(options+[None],2):
            if q is not None: keep(derive(((0,1,2),)*2,(p,q),(),False))
        for p in options:
            keep(derive(((0,1,2),)*2,(p,p),(),False))
        print("depth",r,"in oriented",len(options),"frontier",len(kept),"placements",visits,"seconds",round(monotonic()-start,2),flush=True)
        for d,m in kept:
            if min(d)==3:
                print("nonempty min-degree-three grammar survivor at bounded cutoff",D,flush=True)
                return kept
        if pool==kept: return kept
        pool=kept
    return pool
if __name__=="__main__":
    p=ArgumentParser();p.add_argument("--depth",type=int,default=3);p.add_argument("--bound",type=int,default=16);p.add_argument("--placements",type=int,default=100000)
    args=p.parse_args()
    D=args.bound
    run(args.depth,args.placements)
