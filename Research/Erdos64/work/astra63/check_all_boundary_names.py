"""Small tests of two projections used in all_boundary_names.md.

Uses a forest test on real label names and synthetic real paths.
No control invokes an assumed asymptotic cutoff.
"""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
rng=Random(385)
stats=Counter()

def witness(x,y,skip,adj):
    back={x:None};stack=[x]
    for a in stack:
        if a==y:break
        for b,e in adj[a]:
            if e==skip or b in back:continue
            stack.append(b);back[b]=(a,e)
    if y not in back:return None
    nodes=[];cur=y
    while cur!=x:
        before,e=back[cur];nodes.append((before,cur,e));cur=before
    return nodes[::-1]

def activation(n):
    h=rng.randint(2,14);colors=rng.randint(2,7)
    labels=list(range(h)); owners=[]
    edges=[];routes=[];shared=set();multiple=[]
    # Generate disjoint components outside labels.  At most one bin of
    # each color occurs inside a component, and routes of different
    # colors can meet at the component's shared joints.
    for j in range(n):
        p=rng.randint(1,min(h//2,colors))
        names=rng.sample(labels,2*p); cs=rng.sample(range(colors),p)
        v=("shared",j)
        shared.add(v)
        for k,c in enumerate(cs):
            x,y=names[2*k:2*k+2]
            mid=[("real",j,k,t) for t in range(rng.randint(2,10))]
            mid.insert(1,v)
            R=[x]+mid+[y]
            if rng.getrandbits(1):R=R[::-1]
            routes.append(R)
            edges.append((x,y,c))
    used=set()
    for c in range(colors):
        graph=defaultdict(list)
        for i,(x,y,d) in enumerate(edges):
            if c==d:
                graph[x].append((y,i));graph[y].append((x,i))
        bridges=0
        for i,(x,y,d) in enumerate(edges):
            if c!=d:continue
            J=witness(y,x,i,graph)
            if J is None:
                bridges+=1
                continue
            loop=[]
            for a,b,e in [(x,y,i)]+J:
                p=routes[e]
                if p[0]!=a:p=p[::-1]
                assert p[0]==a and p[-1]==b
                loop+=p[:-1]
            assert len(set(loop))==len(loop)
            assert len(loop)>2
            stats["nonbridge real openings"]+=1
            stats["parallel-pair closures"]+=len(J)==1
            remaining=set(routes[i][1:-1])-shared
            assert remaining.isdisjoint(used)
            used.update(remaining)
        assert bridges<=h-1
        stats["bridges charged"]+=bridges

def direct():
    for n in range(2,10):
        edges=list(combinations(range(n),2))
        for _ in range(100):
            rng.shuffle(edges)
            active=edges[:rng.randrange(1,len(edges)+1)]
            adj=defaultdict(list)
            for e,(x,y) in enumerate(active):
                adj[x].append((y,e));adj[y].append((x,e))
            for i,(x,y) in enumerate(active):
                q=witness(y,x,i,adj)
                if q is None:continue
                physical=[]
                for a,b,e in [(x,y,i)]+q:
                    physical.extend([a,("middle",e)])
                assert len(set(physical))==len(physical)
                assert len(physical)==2*(1+len(q))
                stats["two-edge projection multipliers"]+=1

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    direct()
    for i in range(600):activation(rng.randrange(1,55))
    for name,count in stats.items():print(name,count)
    print("all assertions passed")
