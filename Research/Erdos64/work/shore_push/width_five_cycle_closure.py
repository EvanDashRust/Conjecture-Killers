"""Exact short-cycle transfer for true cubic leaf cuts of width at most five.

Lengths count used physical vertices. Ports are half-edges at the boundary.
A dominated table is discarded only for existence of a forbidden-free closed
graph, without a lower bound on order or additional ambient connectivity.
"""
from functools import lru_cache
from itertools import combinations, permutations
from argparse import ArgumentParser

@lru_cache(None)
def states(d):
    pairs = list(combinations(range(d), 2))
    double = []
    for a,b,c,e in combinations(range(d),4):
        double.extend((((a,b),(c,e)),((a,c),(b,e)),((a,e),(b,c))))
    return ((),) + tuple((p,) for p in pairs) + tuple(double)

@lru_cache(None)
def reorder_indices(d, order):
    s = states(d)
    return tuple(s.index(tuple(sorted(tuple(sorted((order[a],order[b]))) for a,b in match))) for match in s)

@lru_cache(None)
def all_indices(d):
    return tuple(reorder_indices(d,p) for p in permutations(range(d)))

def reorder(table, idx):
    return tuple(table[i] for i in idx)

@lru_cache(maxsize=50000)
def canonical(t,d):
    return min(reorder(t,idx) for idx in all_indices(d))

@lru_cache(None)
def orientations(t,d,q,ordered):
    result=set()
    for tips in combinations(range(d),q):
        rest=tuple(i for i in range(d) if i not in tips)
        orders=permutations(tips) if ordered else (tips,)
        for arr in orders:
            result.add(reorder(t,reorder_indices(d,arr+rest)))
    return tuple(result)

@lru_cache(None)
def program(a,b,q):
    d=a+b-2*q
    out=states(d)
    ops=[[] for _ in out]
    circles=[]
    for i,left in enumerate(states(a)):
        for j,right in enumerate(states(b)):
            if not i and not j: continue
            used_l={x for p in left for x in p if x<q}
            used_r={x for p in right for x in p if x<q}
            if used_l!=used_r: continue
            edges=list(left)+[(a+x,a+y) for x,y in right]+[(x,a+x) for x in used_l]
            adj={}
            for x,y in edges:
                adj.setdefault(x,[]).append(y)
                adj.setdefault(y,[]).append(x)
            remain=set(adj)
            paths=[]
            loops=0
            for x in adj:
                if x not in remain: continue
                stack=[x]
                ends=[]
                while stack:
                    z=stack.pop()
                    if z not in remain: continue
                    remain.remove(z)
                    if len(adj[z])==1: ends.append(z-q if z<a else z-2*q)
                    stack.extend(adj[z])
                if ends: paths.append(tuple(sorted(ends)))
                else: loops+=1
            if loops:
                if not paths and loops==1: circles.append((i,j))
            else:
                assert len(paths)<=2 or d>=6
                if len(paths)<=2: ops[out.index(tuple(sorted(paths)))].append((i,j))
    return circles,ops

def run(limit, max_rounds, marked=False, any_degree=False, allow_three=False, triangles=False, all_cuts=False):
    cap=(1<<(limit+1))-1
    forbidden=sum(1<<n for n in ([2]+([] if triangles else [3])+[1<<k for k in range(2,limit.bit_length()) if (1<<k)<=limit]))
    @lru_cache(maxsize=200000)
    def add(x,y):
        result=0
        while x:
            low=x&-x
            result |= y << (low.bit_length()-1)
            x-=low
        return result & cap
    def glue(t,u,prog):
        circles,ops=prog
        if any(add(t[i],u[j]) & forbidden for i,j in circles): return None
        vals=[1]
        for line in ops[1:]:
            mask=0
            for i,j in line: mask |= add(t[i],u[j])
            vals.append(mask)
        return tuple(vals)
    def insert(z,book,d):
        z=canonical(z,d)
        if z in book: return False
        zz=[reorder(z,idx) for idx in all_indices(d)]
        def sub(x,y): return all((a & ~b)==0 for a,b in zip(x,y))
        if any(sub(s,v) for s in book for v in zz): return False
        for s in tuple(book):
            if any(sub(v,s) for v in zz): book.remove(s)
        book.add(z)
        return True
    # Singleton: a path may enter and depart that same real vertex once.
    pool={3:{(1,2,2,2)},4:set(),5:set()}
    if all_cuts: pool.update({1:set(),2:set()})
    if any_degree:
        for d in (4,5):
            pool[d].add(tuple(1 if not s else 2 if len(s)==1 else 0 for s in states(d)))
    done=set()
    for step in range(1,max_rounds+1):
        old={d:tuple(sorted(s)) for d,s in pool.items()}
        for a in old:
            for b in range(a,6):
                if b not in old: continue
                for t in old[a]:
                    for u in old[b]:
                        if a==b and u<t: continue
                        key=(a,b,t,u)
                        if key in done: continue
                        done.add(key)
                        for d in (list(range(6)) if all_cuts else [0,3,4,5] if allow_three else [0,4,5]):
                            if d==0 and (a!=b or (a==3 and not (allow_three or all_cuts))): continue
                            if (a+b-d)%2: continue
                            q=(a+b-d)//2
                            if not (0 if all_cuts else 1)<=q<=min(a,b): continue
                            prog=program(a,b,q)
                            for l in orientations(t,a,q,False):
                                for r in orientations(u,b,q,True):
                                    ans=glue(l,r,prog)
                                    if ans is None: continue
                                    if d==0:
                                        print('surviving closed table',step,a,t,u,flush=True)
                                        return False
                                    insert(ans,pool[d],d)
        print('round',step,'minimal tables', {d:len(s) for d,s in pool.items()},flush=True)
        if all(set(old[d])==pool[d] for d in pool):
            print('fixed point: no closed survivor',flush=True)
            print('tables', {d:sorted(s) for d,s in pool.items()})
            if marked:
                tests=bad=0
                examples=[]
                for d in ((3,4,5) if any_degree else (3,)):
                    for a in pool:
                        for b in range(a,6):
                            if b not in pool or (a+b-d)%2: continue
                            q=(a+b-d)//2
                            if not (0 if all_cuts else 1)<=q<=min(a,b): continue
                            prog=program(a,b,q)
                            for t in pool[a]:
                                for u in pool[b]:
                                    for x in orientations(t,a,q,False):
                                        for y in orientations(u,b,q,True):
                                            z=glue(x,y,prog)
                                            if z is None: continue
                                            singles=z[1:1+d*(d-1)//2]
                                            if any(m & (2 if triangles else 6) for m in singles): continue
                                            tests+=1
                                            for skip in range(d):
                                                if not any(((val<<1)&forbidden) for pair,val in zip(combinations(range(d),2),singles) if skip not in pair):
                                                    bad+=1
                                                    if len(examples)<4: examples.append((d,a,b,skip,z))
                print('vertex-deletion survivors',tests,'single-edge survivors',bad,examples)
            return True
    print('round bound reached; unknown')
    return None

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--limit',type=int,default=8)
    ap.add_argument('--rounds',type=int,default=50)
    ap.add_argument('--marked',action='store_true')
    ap.add_argument('--any-degree',action='store_true',help='also allow degree four and five')
    ap.add_argument('--allow-three',action='store_true',help='allow nontrivial three-edge cuts')
    ap.add_argument('--triangles',action='store_true',help='retain graphs containing triangles')
    ap.add_argument('--all-cuts',action='store_true',help='allow every positive cut size through five')
    args=ap.parse_args()
    run(args.limit,args.rounds,args.marked,args.any_degree,args.allow_three,args.triangles,args.all_cuts)

