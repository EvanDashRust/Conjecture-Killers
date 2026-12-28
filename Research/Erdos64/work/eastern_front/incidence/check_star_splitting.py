"""Finite checks for StarSplitting.md, using only the Python standard library."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product

def power(n):
    return n >= 4 and not (n & (n - 1))

def path_edges(vertices):
    return list(zip(vertices, vertices[1:]))

def wheel():
    # Unsuppressed rim, spokes with their triangular detours.
    edges = [(i, (i+1) % 48) for i in range(48)]
    leaves = [0,8,16,32]
    for j,v in enumerate(leaves):
        z,t = 49+2*j,50+2*j
        edges.extend([(48,z),(z,v),(z,t),(t,v)])
    def cycle_counts(edges):
        adj = defaultdict(set)
        for x,y in edges:
            adj[x].add(y)
            adj[y].add(x)
        totals = Counter()
        def visit(start,path):
            for y in adj[path[-1]]:
                if y==start and len(path)>=3 and path[1]<path[-1]:
                    totals[len(path)]+=1
                if y>start and y not in path:
                    visit(start,path+[y])
        for start in adj:
            visit(start,[start])
        return sorted(totals.items())
    physical = cycle_counts(edges)
    assert all(not power(k) for k,_ in physical)
    print("Core physical cycle counts", physical)
    rim = [(i,(i+1)%12) for i in range(12)]
    pairs = [(0,2,4,8),(0,4,2,8),(0,8,2,4)]
    for a,b,c,d in pairs:
        projected = cycle_counts(rim+[(a,b),(c,d)])
        assert dict(projected).get(8,0)>0
        print("Split", (a,b), (c,d), "projected cycle counts", projected)

def padded(L=256, D=16384):
    assert power(L) and power(D)
    leaves = {0,2,4,8}
    adj = defaultdict(set)
    def add(x,y):
        assert x!=y and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)
    old_high = {"c"} | {f"{t}{i}" for t in "rq" for i in range(12)}
    cubic = set()
    owner = {}
    paths = {}
    def register(name, high, p):
        paths[name] = p
        owner[name] = high
        cubic.update(p)
        for x,y in path_edges(p):
            add(x,y)
    for i in range(12):
        r,q=f"r{i}",f"q{i}"
        w=[f"W{i}:{j}" for j in range(L+9)]
        t=[f"T{i}:{j}" for j in range(2)]
        register(f"W{i}",q,w)
        register(f"T{i}",r,t)
        add(f"q{(i-1)%12}",w[0])
        for j in (L,L+1,L+4):
            add(q,w[j])
        add(r,w[L+5])
        add(f"r{(i+1)%12}",w[L+7])
        for v in t:
            add(r,v)
        if i in leaves:
            add("c",t[0])
    fresh=[]
    for v in sorted(cubic):
        while len(adj[v])<3:
            fresh.append(f"f{len(fresh)}")
            add(v,fresh[-1])
    high=old_high|set(fresh)
    assert set(adj)==high|cubic and not high&cubic
    assert all(len(adj[v])==4 and adj[v]<=cubic for v in old_high)
    assert all(len(adj[v])==1 and adj[v]<=cubic for v in fresh)
    assert all(len(adj[v])==3 for v in cubic)
    assert len(set(owner.values()))==len(owner)==24
    for name,p in paths.items():
        for j,v in enumerate(p):
            expected = set(p[max(0,j-1):j]+p[j+1:j+2])
            assert adj[v]&cubic==expected
        assert len(adj[owner[name]]-set(p)) in (1,2)
        if name[0]=="W":
            left = p[1:L+5]
            after = p[L+8:-1]
            assert len(left)//3+1+len(after)//3==(len(p)-2)//3
            assert all(len(adj[v]&high)==1 for v in p[L+5:L+8])
    old_edges = sum(map(len,adj.values()))//2
    assert old_edges==24*L+288
    assert len(fresh)==12*L+80
    # Every component after a vertex deletion meets the boundary.
    # Equivalently the old graph plus one apex joined to the boundary
    # stays connected after every old vertex deletion.
    def search(avoid, starts):
        reached=set(starts)-{avoid}
        queue=deque(reached)
        while queue:
            v=queue.popleft()
            for x in adj[v]:
                if x!=avoid and x not in reached:
                    reached.add(x)
                    queue.append(x)
        return len(reached)
    assert search(None,["c"])==len(adj)
    # Single fresh leaf deletions cannot disconnect the old graph.
    for v in sorted(cubic|old_high):
        assert search(v,fresh)==len(adj)-1
    # The cyclic order on fresh terminals plus the opposite matching,
    # described here before replacing each edge by a D+1 edge path.
    m = len(fresh)
    ring = path_edges(fresh+[fresh[0]])+list(zip(fresh[:m//2],fresh[m//2:]))
    assert len({frozenset(edge) for edge in ring})==len(ring)
    assert set(Counter(v for edge in ring for v in edge).values())=={3}
    assert len(ring)+old_edges<D
    # Non-leaf edges off the 12 prefix paths of length L+1.
    short=old_edges-len(fresh)-12*(L+1)
    assert short==196 and short+12<L
    print("Base vertices, edges, fresh terminals",len(adj),old_edges,m)
    print("Two padding tests",short+12,"<",L,"and",old_edges+len(ring),"<",D)
    print("Completed vertices",len(adj)+D*len(ring))
    print("Degree histogram", {2:D*len(ring),3:len(cubic),4:len(high)})

def separator_test():
    # One central block with three free branches and any remaining
    # branch constrained even. Each branch ends at a separator, and
    # each separator has up to three pendant leaves. Test all subcycles.
    def matchings(items):
        if not items:
            yield ()
        else:
            a,*tail = items
            for i,b in enumerate(tail):
                for rest in matchings(tail[:i]+tail[i+1:]):
                    yield ((a,b),)+rest
    def separator_uses(pairing):
        return [i for a,b in pairing for i in {a[0],b[0]}]
    states,choices=0,0
    for sizes in ((3,3,3),(3,3,3,3),(2,2,2,2,2)):
        leaves=[(i,j) for i,n in enumerate(sizes) for j in range(n)]
        count=0
        for n in range(0,len(leaves)+1,2):
            for on in combinations(leaves,n):
                groups=[[a for a in on if a[0]==i] for i in range(len(sizes))]
                if any(len(g)%2 for g in groups[3:]):
                    continue
                count+=1
                pairs=[]
                pending=[]
                for g in groups:
                    if len(g)%2:
                        pending.append(g.pop())
                    pairs.extend(zip(g[::2],g[1::2]))
                assert len(pending)<=2
                if pending:
                    pairs.append(tuple(pending))
                for t in range(1,len(pairs)+1):
                    for picked in combinations(pairs,t):
                        remaining=sorted(a for edge in picked for a in edge)
                        for alt in matchings(remaining):
                            uses=separator_uses(alt)
                            if len(uses)!=len(set(uses)):
                                continue
                            assert set(map(frozenset,alt))==set(map(frozenset,picked))
                            choices+=1
        assert count==2**(len(leaves)-1-(len(sizes)-3))
        states+=count
        print("Separator branches",sizes,"binary dimension",count.bit_length()-1)
    print("States and compatible exterior linkages",states,choices)

if __name__=="__main__":
    wheel()
    padded()
    separator_test()
