"""Finite geometry checks. Does not test sparse-price asymptotics."""
from itertools import combinations
from random import Random


def pair(a, b):
    return min(a,b), max(a,b)


def components(V, adj):
    left=set(V)
    while left:
        C={left.pop()}
        pending=list(C)
        while pending:
            v=pending.pop()
            W=adj[v] & left
            pending.extend(W)
            C |= W
            left -= W
        yield C


def check(graph, k, active):
    L=set(range(k))
    marks={0, k-1}
    bare=L.copy()
    changed=0
    for u,v in active:
        if u in L and v in L:
            marks.update((u,v))
    for C in components(set(graph)-L,graph):
        feet=set.union(*(graph[v]&L for v in C))
        assert len(feet) >= 2
        chosen=[e for e in active if set(e) & C]
        if not chosen:
            bare |= C
            continue
        marks.update(feet)
        # Independently enumerate all proper paths with each assigned start.
        for i in feet:
            seen=set()
            stack=[(i,z,{pair(i,z)}) for z in graph[i] & C]
            while stack:
                v,u,edges=stack.pop()
                used=set().union(*map(set,edges))
                if u in L:
                    seen |= edges
                    continue
                for z in graph[u]-used:
                    stack.append((u,z,edges|{pair(u,z)}))
            assert set(chosen) <= seen
            changed += 1
    for v in bare-marks:
        assert graph[v] <= bare
        assert all(pair(v,u) not in active for u in graph[v])
    return changed


def geometry():
    rng=Random(627)
    total=0
    for trial in range(2000):
        n=rng.randrange(5,11)
        k=rng.randrange(2,n)
        graph={i:set() for i in range(n)}
        E={pair(i,(i+1)%n) for i in range(n)}
        E |= {e for e in combinations(range(n),2) if rng.random()<.13}
        for i,j in E:
            graph[i].add(j)
            graph[j].add(i)
        active={e for e in sorted(E) if rng.random()<.32}
        total += check(graph,k,active)
    print("two-connected fixtures",2000,"assigned green starts",total)


def triples():
    rng=Random(15527)
    checked=0
    for _ in range(4000):
        t=rng.randrange(2,30)
        # Three approaches of length <=2t in a shortest tree,
        # ending at distinct pendant feet. All pair lengths <=4t.
        parent={0:None}
        for i in range(1,t):
            parent[i]=rng.randrange(i)
        foot=[]
        for i in range(3):
            base=rng.randrange(t)
            p=[3*t+i]
            while base is not None:
                p.append(base)
                base=parent[base]
            foot.append(p)
        def length(a,b):
            return min(foot[a].index(v)+foot[b].index(v)
                       for v in set(foot[a]) & set(foot[b]))
        for b in range(3):
            a,c=(b+1)%3,(b+2)%3
            assert length(a,b)+length(b,c)>=length(a,c)+2
            assert length(a,c)<=4*t
            checked+=1
    print("pendant inequalities",checked)
    for size in range(1,129):
        adj=[set() for _ in range(size)]
        for i in range(size):
            for j in rng.sample(range(size),min(5,size)):
                if j!=i and max(len(adj[i]),len(adj[j]))<3:
                    adj[i].add(j)
                    adj[j].add(i)
        left=set(range(size))
        selected=0
        while left:
            v=left.pop()
            left-=adj[v]
            selected+=1
        assert selected*4>=size
    print("prefix conflict lists",128)


if __name__=="__main__":
    geometry()
    triples()
