"""Explicit graph, compressed exact length sets, and marked price checks."""
from itertools import combinations

class Graph:
    def __init__(self):
        self.nbr=[]
    def new(self):
        self.nbr.append(set())
        return len(self.nbr)-1
    def edge(self,x,y):
        assert x!=y and x not in self.nbr[y]
        self.nbr[x].add(y)
        self.nbr[y].add(x)
    def chain(self,x,y,m,w):
        assert 2*w<=m-1
        for i in range(1,m+1):
            z=y if i==m else self.new()
            self.edge(x,z)
            if i%2==0 and i<=2*w:
                b=self.new()
                self.edge(x,b)
                self.edge(b,z)
            x=z
    def body(self,K,kind):
        x,y=self.new(),self.new()
        if kind=='L':
            self.chain(x,y,28*K,12*K)
            self.chain(x,y,40*K+2,18*K-2)
        else:
            self.chain(x,y,4*K-1,2*K-2)
            i,j=self.new(),self.new()
            self.edge(x,i)
            self.edge(j,y)
            self.chain(i,j,24*K-5,0)
            self.chain(i,j,48*K-2,0)
            self.chain(i,j,126*K-2,50*K)
        return x,y
    def two_connected(self):
        g=self.nbr
        n=len(g)
        order=[-1]*n
        low=[0]*n
        parent=[-1]*n
        order[0]=low[0]=0
        count=1
        root_children=0
        stack=[(0,iter(g[0]))]
        while stack:
            u,it=stack[-1]
            v=next(it,None)
            if v is None:
                stack.pop()
                p=parent[u]
                if p!=-1:
                    if p!=0:
                        assert low[u]<order[p]
                    low[p]=min(low[p],low[u])
            elif order[v]<0:
                parent[v]=u
                if u==0:
                    root_children+=1
                order[v]=low[v]=count
                count+=1
                stack.append((v,iter(g[v])))
            elif v!=parent[u]:
                low[u]=min(low[u],order[v])
        assert count==n and root_children==1

def norm(rows):
    out=[]
    for a,b in sorted(rows):
        if not out or a>out[-1][1]+1:
            out.append((a,b))
        else:
            out[-1]=(out[-1][0],max(out[-1][1],b))
    return out

def extend(X,Y):
    return norm((a+c,b+d) for a,b in X for c,d in Y)

def powers(lo,hi):
    p=4
    while p<lo:
        p*=2
    while p<=hi:
        yield p
        p*=2

def actual(g,roots):
    """Recover all serial prices by suppressing triangle tips and degree two."""
    g.two_connected()
    adj=g.nbr
    tips={}
    omit=set()
    for v,n in enumerate(adj):
        if len(n)==2:
            x,y=sorted(n)
            if x in adj[y]:
                assert (x,y) not in tips and v not in roots
                tips[x,y]=v
                omit.add(v)
    assert all(not (adj[v]&omit) for v in omit)
    small={v: n-omit for v,n in enumerate(adj) if v not in omit}
    hubs={v for v,n in small.items() if len(n)!=2}|set(roots)
    edges=[]
    seen=set()
    for v in hubs:
        for q in small[v]:
            if tuple(sorted((v,q))) in seen:
                continue
            start,prev,cost,width=v,v,0,0
            while True:
                edge=tuple(sorted((prev,q)))
                assert edge not in seen
                seen.add(edge)
                cost+=1
                width+=int(edge in tips)
                if q in hubs:
                    break
                x,=small[q]-{prev}
                prev,q=q,x
            assert start!=q
            edges.append((start,q,cost,width))
    assert len(seen)*2==sum(map(len,small.values()))
    mesh={v:[] for v in hubs}
    for i,(x,y,d,w) in enumerate(edges):
        mesh[x].append((i,y,d,w))
        mesh[y].append((i,x,d,w))
    def walk(x,y,visited,used,L,U):
        for i,v,d,w in mesh[x]:
            if i in used:
                continue
            if v==y:
                yield L+d,U+d+w
            elif v not in visited:
                yield from walk(v,y,visited|{v},used|{i},L+d,U+d+w)
    cycles=norm([(3,3)]+[pair for x in hubs for pair in walk(x,x,{x},set(),0,0)])
    assert all(not list(powers(a,b)) for a,b in cycles)
    if roots:
        s,t=roots
        return norm(walk(s,t,{s},set(),0,0)),cycles
    return [],cycles

def graph_check(K):
    for letter in ('L','E','LE'):
        g=Graph()
        ends=[g.body(K,z) for z in letter]
        if len(ends)==2:
            for x,y in zip(*ends):
                g.edge(x,y)
            roots=()
        else:
            roots=ends[0]
        counts=(len(g.nbr),sum(len(n)==2 for n in g.nbr))
        expected={'L':(98*K,38*K+4),'E':(254*K-12,150*K-10),
                  'LE':(352*K-12,188*K-10)}
        assert counts==expected[letter]
        M,C=actual(g,roots)
        assert M==menus(K).get(letter,[])
        print('literal graph',K,letter,counts,'cycle intervals',C)

def menus(K):
    return {'L':[(28*K,40*K),(40*K+2,58*K)],
            'E':[(4*K-1,6*K-3),(24*K-3,24*K-3),
                 (48*K,48*K),(126*K,176*K)]}

def trials(K):
    M=menus(K)
    L,E=M['L'],M['E']
    assert max(b-2*a-2 for a,b in L)<=0
    assert all(c<5*b for (a,b),(c,d) in zip(E,E[1:]))
    limit=4096*K
    banned=norm((max(1,(P-b)//2),min(limit,P-a))
                for a,b in E for P in powers(4,2*limit+b+1)
                if max(1,(P-b)//2)<=min(limit,P-a))
    assert banned==[(1,limit)]
    assert any(list(powers(a+1,b+1)) for a,b in E)
    lsum=[[(0,0)]]
    esum=[[(0,0)]]
    for _ in range(10):
        lsum.append(extend(lsum[-1],L))
        esum.append(extend(esum[-1],E))
    tests=0
    for p,A in enumerate(lsum):
        for q,B in enumerate(esum):
            if not p+q:
                continue
            T=max(2*K,p+q+1)
            good=norm((max(0,P-b),min(T,P-a))
                      for a,b in extend(A,B) for P in powers(a,b+T)
                      if max(0,P-b)<=min(T,P-a))
            assert good==([(0,1),(3,T)] if p==q==1 else [(0,T)])
            tests+=1
    return tests

if __name__=='__main__':
    graph_check(16)
    print('ring count vectors',sum(trials(1<<j) for j in range(4,31)))
    print('forbidden interval starts verified through 4096K at each of 27 scales')
