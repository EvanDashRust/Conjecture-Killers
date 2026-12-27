"""Exact uniform prices in two cubic controls. Python 3.10+, assertions on.
The base descriptions follow https://hexagonmath.org/pdf/2612.08077v1.
All graph, turn, transmission, and positive witness checks are local here.
"""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path

assert __debug__
ROUTES = json.loads(Path(__file__).with_name('uniform_routes.json').read_text())
H = [(1,3),(3,4),(4,2),(5,1),(2,6),(3,5),(5,0),(0,6),(6,4)]
F = H + [(i+7,j+7) for i,j in H] + [(1,8),(2,14),(9,14)]
EDGES = {'H':H, 'F':F}
PORTS = {'H':(0,1,2), 'F':(14,7,0)}
SIZE = {'H':7, 'F':15}


def link(g,u,v):
    assert u!=v and v not in g[u] and u not in g[v]
    g[u].add(v)
    g[v].add(u)


def pole(k):
    graph=[set() for _ in range(SIZE[k])]
    for i,j in EDGES[k]:
        link(graph,i,j)
    assert all(len(a)==3-(i in PORTS[k]) for i,a in enumerate(graph))
    return graph


def base370():
    q=[[(i+1)%30,(i-1)%30] for i in range(30)]
    for j in range(5):
        for u,v in ((29,12),(28,7),(26,3)):
            x,y=(u+6*j)%30,(v+6*j)%30
            q[x].append(y)
            q[y].append(x)
    kind=['H' if i in (7,8,12,13,16,17,22,23,25,26) else 'F' for i in range(30)]
    short=[1,2,9,4,5,18,5,6,15,10,19,10,29,4,21,14,15,0,19,20,
           27,20,1,6,11,24,3,28,29,0]
    return order(q,kind,short)


def periodic(d):
    assert d in (1,31)
    triples=[(max(0,(y-2)//2),y,0) for y in range(1,18)]
    triples.extend([(8,16,12),(8,11,18),(9,17,10),(9,10,15),(10,14,22),
                    (11,18,0),(12,14,29),(12,18,27),(13,15,3),(13,16,11),
                    (15,19,0),(17,19,14),(18,19,1)])
    q=[[] for _ in range(20*d)]
    for x,y,z in triples:
        for j in range(d):
            u,v=x+20*j,y+20*((j+z)%d)
            q[u].append(v)
            q[v].append(u)
    kinds=['H' if i%20 in (4,14,16) else 'F' for i in range(20*d)]
    dest=(1,5,0,9,11,12,2,17,3,17,9,8,18,15,12,6,13,19,11,15)
    short=[next(w for w in vs if w%20==dest[i%20]) for i,vs in enumerate(q)]
    return order(q,kinds,short)


def order(q,kind,short):
    for i,vs in enumerate(q):
        assert len(vs)==len(set(vs))==3 and i not in vs and short[i] in vs
        assert all(i in q[j] for j in vs)
    return [[s]+[v for v in vs if v!=s] for s,vs in zip(short,q)],kind


def check_three_connected(q,period):
    n=len(q)
    # Checking all two-site deletions implies the smaller deletions here.
    # The first deletion can be translated into a period.
    assert all(tuple((w+period)%n for w in q[i])==tuple(q[(i+period)%n])
               for i in range(n))
    for a in range(period):
        for b in range(n):
            if a==b:
                continue
            u=next(i for i in range(n) if i not in (a,b))
            seen={u,a,b}
            queue=[u]
            for x in queue:
                for y in q[x]:
                    if y not in seen:
                        seen.add(y)
                        queue.append(y)
            assert len(seen)==n


class Expansion:
    def __init__(self,spec,n,period):
        self.q,self.kind=spec
        q=self.q
        assert self.kind==self.kind[:period]*(len(q)//period)
        check_three_connected(q,period)
        self.G=g=[set() for _ in range(n)]
        self.offset=[]
        owner=[]
        i=0
        for k in self.kind:
            owner.extend([len(self.offset)]*SIZE[k])
            self.offset.append(i)
            for x,y in EDGES[k]:
                link(g,i+x,i+y)
            i+=SIZE[k]
        assert i==n
        self.seams={}
        for u,vs in enumerate(q):
            for v in vs:
                if u<v:
                    x,y=self.socket(u,v),self.socket(v,u)
                    self.seams[u,v]=(x,y)
                    link(g,x,y)
        assert all(len(a)==3 for a in g)
        distances=[]
        first_dyadic=64 if n==370 else 128
        example=None
        for (u,v),(x,y) in self.seams.items():
            if u>=period:continue
            # BFS without this seam, giving the shortest cycle through it.
            dist={x:0}
            parent={x:None}
            queue=[x]
            for a in queue:
                for b in sorted(g[a]):
                    if (a,b)==(x,y) or b in dist:continue
                    dist[b]=dist[a]+1
                    parent[b]=a
                    queue.append(b)
                if y in dist:break
            distances.append(dist[y]+1)
            if example is None and distances[-1]<=first_dyadic:
                path=[]
                vtx=y
                while vtx is not None:
                    if not path or path[-1]!=owner[vtx]:
                        path.append(owner[vtx])
                    vtx=parent[vtx]
                assert len(path)==len(set(path))>=3
                if sum(SIZE[self.kind[w]] for w in path)>=first_dyadic:
                    example=path
        assert min(distances)>(32 if n==370 else 64)
        print(n,'sites, 3-connected base, minimum external cycle',min(distances))
        self.physical_cycle(example,first_dyadic)

    def physical_cycle(self,seq,D):
        assert seq is not None
        q=self.q
        paths=[]
        for vtx,u in enumerate(seq):
            i=q[u].index(seq[vtx-1])
            j=q[u].index(seq[(vtx+1)%len(seq)])
            paths.append(menu(self.kind[u],i,j))
        extra=D-len(seq)-sum(min(m) for m in paths)
        assert extra>=0
        route=[]
        for u,m in zip(seq,paths):
            add=min(extra,max(m)-min(m))
            route.extend(self.offset[u]+v for v in m[min(m)+add])
            extra-=add
        assert not extra and len(route)==len(set(route))==D
        assert all(route[i-1] in self.G[v] for i,v in enumerate(route))
        print('Physical cycle',D,'through base sites',seq)

    def socket(self,u,v):
        return self.offset[u]+PORTS[self.kind[u]][self.q[u].index(v)]


@cache
def paths(k,x,y):
    g=pole(k)
    out=[]
    def step(p):
        if p[-1]==y:
            out.append(p)
        else:
            for v in sorted(g[p[-1]]-set(p)):
                step(p+(v,))
    step((x,))
    return tuple(out)


@cache
def menu(k,i,j):
    return {len(p)-1:p for p in paths(k,PORTS[k][i],PORTS[k][j])}


@cache
def tripod(k,dist):
    for center in range(SIZE[k]):
        options=[[p for p in paths(k,center,t) if len(p)==d+1]
                 for t,d in zip(PORTS[k],dist)]
        for arms in product(*options):
            if len(set().union(*arms))==1+sum(dist):
                return arms
    raise AssertionError((k,dist))


def local_checks():
    for k in EDGES:
        g=pole(k)
        g.append(set())
        for u in PORTS[k]:
            link(g,u,SIZE[k])
        check_three_connected(g,len(g))
        vals={len(p) for x,y in EDGES[k] for p in paths(k,x,y) if len(p)>2}
        assert not vals.intersection([4,8,16])
        if k=='F':
            assert {6,12}<=vals
        for i,j in combinations(range(3),2):
            low=(2 if k=='H' else 3) if i==0 else (3 if k=='H' else 5)
            assert set(menu(k,i,j))==set(range(low,SIZE[k]))
        print(k,'3-connected cap and internal cycles',sorted(vals))
    for arm in ((2,1,2),(2,2,1),(0,2,2)):
        tripod('H',arm)
    for s,x in product((2,5),repeat=2):
        d=(s,x,7-x)
        arms=tripod('F',d)
        print('F tripod',d,arms)


def reverse(x):
    return 0 if not x else ((x-1)^1)+1


@cache
def rows(k,L):
    # Independent search over physical vertex transitions. Each key is a
    # boundary word with a branch flag. Keep least cost through two.
    assert L in (2,4)
    g=pole(k)
    n=len(g)
    order=(1,3,5,0,6,4,2) if k=='H' else (3,1,5,0,4,6,2,14,9,11,13,7,10,8,12)
    assert sorted(order)==list(range(n))
    ports=PORTS[k]
    nbr=[sorted(a)+([n+ports.index(i)] if i in ports else [])
         for i,a in enumerate(g)]
    forms=[(0,0,0),(1,1,1),(1,1,0),(L,L,0)]
    if L==4:
        forms.append((2,3,0))
    forms=sorted(set(w for f in forms for w in permutations(f)))
    assigned={}
    out={}
    def scan(j,cost,flag):
        if j==n:
            w=tuple(assigned[t,n+i] for i,t in enumerate(ports))
            key=w,flag
            out[key]=min(out.get(key,3),cost)
            return
        v=order[j]
        for w in forms:
            extra=w.count(1)==2
            if cost+extra>2:
                continue
            if any((u,v) in assigned and reverse(assigned[u,v])!=t for u,t in zip(nbr[v],w)):
                continue
            for u,t in zip(nbr[v],w):
                assigned[v,u]=t
            scan(j+1,cost+extra,flag or 1 in w)
            for u in nbr[v]:
                del assigned[v,u]
    scan(0,0,False)
    assert ((0,0,0),True) not in out
    assert all(sum(t!=0 for t in w)>=2 for (w,flag),cost in out.items()
               if cost<=1 and any(w))
    return out


def propagation(spec,L,allow):
    q,kind=spec
    maxrounds=0
    trials=0
    for exception in combinations_with_replacement(range(len(q)),allow):
        trials+=1
        domains=[{w for (w,flag),cost in rows(k,L).items()
                  if cost<=exception.count(i)} for i,k in enumerate(kind)]
        depth=0
        while True:
            available=[[{reverse(w[j]) for w in D} for j in range(3)] for D in domains]
            D1=[{w for w in D if all(w[j] in available[v][q[v].index(i)]
                                     for j,v in enumerate(q[i]))}
                for i,D in enumerate(domains)]
            if D1==domains:
                break
            domains=D1
            depth+=1
        assert all(D=={(0,0,0)} for D in domains)
        maxrounds=max(maxrounds,depth)
    print(len(q),'base types, price',L,'allowance',allow,'allocations',trials,'all zero by round',maxrounds)


def negatives():
    expected=((0,0,0),(1,1,3),(1,1,4),(1,2,2),(1,3,1),(1,4,1))
    for L in (2,4):
        T=rows('F',L)
        free=tuple(sorted(w for (w,flag),cost in T.items() if not cost))
        assert free==(((0,0,0),) if L==2 else expected)
        print('Price',L,'free F',free)
        for allowance in (1,2):
            counts=[sum(c<=allowance for c in rows(k,L).values()) for k in 'HF']
            print('Rows through cost',allowance,'H/F',counts)
            propagation(base370(),L,allowance)
            propagation(periodic(1),L,allowance)


def homogeneous():
    # A local charge for H, treating the short and long sockets differently.
    def charge(w):
        score=0
        for i,r in enumerate(w):
            t=(0,0,0,1,-1) if i==0 else (0,3,-3,1,-1)
            score+=t[r]
        return score
    R=rows('H',4)
    normal=[charge(w) for (w,f),d in R.items() if d==0 and any(w)]
    exceptional=[charge(w) for (w,f),d in R.items() if d==1]
    doubled=[charge(w) for (w,f),d in R.items() if d==2]
    assert max(normal)==-1 and max(exceptional)==5 and max(doubled)==6
    assert all(sum(v!=0 for v in w)>=2 for (w,f),d in R.items() if not d and any(w))
    assert all(w[0]==1 for (w,f),d in rows('H',2).items() if not d and any(w))
    print('H matched charge maxima',max(normal),max(exceptional),max(doubled))
    # All-F criterion with a single exceptional vertex.
    for (w,f),d in rows('F',4).items():
        if d==1 and all(w):
            assert w.count(1)-w.count(2)<=1
            if w[0]!=1:
                assert w.count(1)-w.count(2)<=0
    # Orientation-sensitive control on K3,3. Rim 0..3, others 4,5.
    q=[[(i+1)%4,(i-1)%4,4+i%2] for i in range(4)]
    q+=[[0,2,5],[1,3,4]]
    words=[(1,2,2)]*4+[(1,1,3),(1,1,4)]
    assert all(rows('F',4)[w,True]==0 for w in words)
    assert all(reverse(words[u][i])==words[v][q[v].index(u)]
               for u in range(6) for i,v in enumerate(q[u]))
    print('F all-active six-type orientation checked')


class Model:
    def __init__(self,G):
        self.G=G
        self.edges=set()

    def edge(self,i,j):
        assert j in self.G.G[i]
        u=tuple(sorted((i,j)))
        assert u not in self.edges
        self.edges.add(u)

    def local(self,u,path):
        h=self.G.offset[u]
        for i,j in zip(path,path[1:]):
            self.edge(h+i,h+j)

    def seam(self,u,v):
        self.edge(self.G.socket(u,v),self.G.socket(v,u))

    def verify(self,L,extras=()):
        adj={}
        for i,j in self.edges:
            adj.setdefault(i,set()).add(j)
            adj.setdefault(j,set()).add(i)
        assert all(len(a) in (2,3) for a in adj.values())
        centers={i for i,a in adj.items() if len(a)==3}
        assert centers and all(len(adj[x])==2 for x in extras)
        centers.update(extras)
        logical=set()
        traces={}
        used=set()
        interior=set()
        for u in centers:
            for start in adj[u]:
                if tuple(sorted((u,start))) in used:
                    continue
                path=[u,start]
                while path[-1] not in centers:
                    v=path[-1]
                    assert v not in interior
                    interior.add(v)
                    x,=adj[v]-{path[-2]}
                    path.append(x)
                assert len(path)==len(set(path))==L+1
                v=path[-1]
                assert v!=u and tuple(sorted((u,v))) not in logical
                logical.add(tuple(sorted((u,v))))
                traces[u,v]=path
                traces[v,u]=path[::-1]
                for i,j in zip(path,path[1:]):
                    e=tuple(sorted((i,j)))
                    assert e not in used
                    used.add(e)
        assert used==self.edges and 2*len(logical)==3*len(centers)-len(extras)
        # Distinct logical neighbors and connectedness.
        assert all(sum(u in e for e in logical)==3-(u in extras) for u in centers)
        count=0
        rest=set(centers)
        while rest:
            count+=1
            root=rest.pop()
            todo=[root]
            for x in todo:
                for i,j in logical:
                    if x in (i,j) and i+j-x in rest:
                        rest.remove(i+j-x)
                        todo.append(i+j-x)
        print(len(self.G.G),'price',L,'branches',len(centers),'bivalents',len(extras),
              'logical edges',len(logical),'components',count,'physical support',len(adj))
        assert count==1
        # These local depth limits are only for a positive demonstration.
        d=({8:8} if len(self.G.G)==370 else {8:16,16:8,32:16}).get(L,4)
        def walk(p):
            if len(p)==d:
                return p if (p[-1],p[0]) in traces else None
            for x in sorted(neighbors[p[-1]]):
                if x>p[0] and x not in p:
                    path=walk(p+[x])
                    if path:
                        return path
        neighbors={i:[] for i in centers}
        for u,v in traces:
            neighbors[u].append(v)
        cycle=next(p for i in sorted(centers) if (p:=walk([i])))
        actual=[]
        for i,v in enumerate(cycle):
            actual.extend(traces[cycle[i-1],v][:-1])
        assert len(actual)==len(set(actual))==L*d
        assert all(tuple(sorted((actual[i-1],v))) in self.edges for i,v in enumerate(actual))
        print('  Lifted logical cycle',d,'to physical length',L*d)
        return logical


def local_height(i,L):
    assert 1<=i<=L
    return (i-1)//2 if i%2 else L-i//2


def route_words(G,L):
    word=ROUTES[str(len(G.G))+'_'+str(L)]
    assert len(G.q)%len(word)==0
    word=word*(len(G.q)//len(word))
    model=Model(G)
    for u,(k,w) in enumerate(zip(G.kind,word)):
        places=[i for i in range(3) if w[i]]
        for i,v in enumerate(G.q[u]):
            assert word[v][G.q[v].index(u)]==reverse(w[i])
            if u<v and w[i]:
                model.seam(u,v)
        if len(places)==3:
            arms=tripod(k,tuple(local_height(z,L) for z in w))
            for arm in arms:
                model.local(u,arm)
        elif places:
            i,j=places
            price=local_height(w[i],L)+local_height(w[j],L)-L
            model.local(u,menu(k,i,j)[price])
    model.verify(L)


def long_paths(G,L):
    # Cut two gaps out of a Hamilton circle. Each of the four free
    # endpoints attaches by its chord to a distinct branch on the circle.
    q=G.q
    n=len(q)
    a=ROUTES['ham']
    H=[a[0]]
    for i in range(1,n):
        y,=(w for w in q[H[-1]] if w%20==a[i%20])
        H.append(y)
    assert n==620 and len(set(H))==n and H[0] in q[H[-1]]
    off,x,r,s=ROUTES['ham_'+str(L)]
    H=H[off:]+H[:off]
    idx={v:i for i,v in enumerate(H)}
    ch={}
    for i in (0,x,r,s):
        j,=(idx[v] for v in q[H[i]] if (idx[v]-i)%n not in (1,n-1))
        ch[i if i else n]=j
    order=sorted(list(ch)+list(ch.values()))
    paths=[]
    for i,j in zip(order,order[1:]):
        if i==r:
            assert j==s
            continue
        coords=([ch[i]] if i in ch else [])+list(range(i,j+1))+([ch[j]] if j in ch else [])
        paths.append([H[t%n] for t in coords])
    return paths


def k4(G,L):
    paths=ROUTES['K4_'+str(L)] if L<512 else long_paths(G,L)
    branches={p[0] for p in paths}|{p[-1] for p in paths}
    assert len(branches)==4
    assert {tuple(sorted((p[0],p[-1]))) for p in paths}==set(combinations(sorted(branches),2))
    model=Model(G)
    roads(G,model,branches,paths,[L]*6)
    assert len(model.verify(L))==6


def roads(G,model,branches,paths,lengths):
    allocated=set(branches)
    dist={'H':(2,1,2),'F':(2,2,5)}
    q=G.q
    for u in branches:
        for arm in tripod(G.kind[u],dist[G.kind[u]]):
            model.local(u,arm)
    assert len(paths)==len(lengths)
    for p,L in zip(paths,lengths):
        assert len(set(p))==len(p) and not (set(p[1:-1]) & allocated)
        allocated.update(p[1:-1])
        for i,j in zip(p,p[1:]):
            model.seam(i,j)
        budget=L-(len(p)-1)
        for v,u in ((p[0],p[1]),(p[-1],p[-2])):
            budget-=dist[G.kind[v]][q[v].index(u)]
        options=[menu(G.kind[v],q[v].index(u),q[v].index(w))
                 for u,v,w in zip(p,p[1:],p[2:])]
        low=sum(min(T) for T in options)
        assert low<=budget<=sum(max(T) for T in options)
        extra=budget-low
        for v,T in zip(p[1:-1],options):
            d=min(extra,max(T)-min(T))
            model.local(v,T[min(T)+d])
            extra-=d
        assert extra==0


def theta(G):
    paths=ROUTES['theta']
    assert all((p[0],p[-1])==(20,6) for p in paths)
    model=Model(G)
    roads(G,model,{20,6},paths,(128,128,64))
    adj={}
    for a,b in model.edges:
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    u,v=sorted(i for i,x in adj.items() if len(x)==3)
    marks=set()
    for y in adj[u]:
        path=[u,y]
        while path[-1]!=v:
            z,=adj[path[-1]]-{path[-2]}
            path.append(z)
            assert z not in path[:-1]
        assert len(path) in (65,129)
        if len(path)==129:
            marks.add(path[64])
    assert len(marks)==2
    assert len(model.verify(64,marks))==5



def run():
    local_checks()
    negatives()
    homogeneous()
    small=Expansion(base370(),370,30)
    big=Expansion(periodic(31),8556,20)
    proto,kind=periodic(1)
    assert all(tuple(v%20 for v in big.q[u])==tuple(proto[u%20]) and
               big.kind[u]==kind[u%20] for u in range(620))
    for G in (small,big):
        L=8
        while 6*L-2<=len(G.G):
            if L<=16 or (L==32 and G is big):
                route_words(G,L)
            else:
                k4(G,L)
            L*=2
        assert 6*L-2>len(G.G)
        print(len(G.G),'first impossible higher price by size for one defect',L)
    theta(small)
    assert 5*128-1>370 and 5*2048-1>8556


if __name__=='__main__':
    run()
