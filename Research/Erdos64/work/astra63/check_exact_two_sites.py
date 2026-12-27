"""Literal finite tests for exact_two_sites.md. No graph library required.

The small test poles have full interior degree but can have internal squares.
This tests only crossing cycles, attachment degree and order. The proof treats
arbitrary simple dyadic-free poles.
"""
from collections import Counter
from itertools import combinations, product


class Graph:
    def __init__(self, count):
        self.adj = [dict() for _ in range(count)]

    def vertex(self):
        v=len(self.adj)
        self.adj.append({})
        return v

    def join(self,x,y,label):
        assert x!=y and y not in self.adj[x]
        self.adj[x][y]=self.adj[y][x]=label

    def passage(self,x,y,k,label):
        assert k>=1
        for _ in range(k-1):
            u=self.vertex()
            self.join(x,u,label)
            x=u
        self.join(x,y,label)

    def terminal(self,x,length,label):
        if length==0:
            return x
        y=self.vertex()
        self.passage(x,y,length,label)
        return y

    def install(self,x,y,kind,extra,label):
        if kind=="D":
            self.passage(x,y,1+extra,label)
            return
        lead=int(kind[0])
        t=lead+extra
        # W1 in the old graph always has its lead on the near end.
        i=1 if extra==0 and t==1 else t//2
        a=self.terminal(x,i,label)
        b=self.terminal(y,t-i,label)
        if kind[1]=="n":
            # K4 minus the edge between a,b.
            c,d=self.vertex(),self.vertex()
            for u,v in combinations((a,b,c,d),2):
                if (u,v)!=(a,b):
                    self.join(u,v,label)
        else:
            # Subdivide one edge of K4 twice. The two new terminals touch.
            c,d,u,v=[self.vertex() for _ in range(4)]
            for h,j in combinations((c,d,u,v),2):
                if (h,j)!=(c,d):
                    self.join(h,j,label)
            for h,j in ((c,a),(a,b),(b,d)):
                self.join(h,j,label)

    def cycles(self,through):
        """All simple cycles visiting a specified corner, once each."""
        start=through
        def dfs(v,seen,labels,first):
            for y,tag in self.adj[v].items():
                extended=labels | {tag}
                if y==start:
                    if len(seen)>=3 and first<v:
                        yield (seen,extended)
                elif y not in seen:
                    yield from dfs(y,seen|{y},extended,first)
        for first,tag in self.adj[start].items():
            yield from dfs(first,{start,first},{tag},first)

    def crossing(self,anchors):
        c=Counter()
        for x in anchors:
            for seen,labels in self.cycles(x):
                if min(seen.intersection(anchors))!=x:
                    continue
                used=labels-{-1}
                if len(used)<2:
                    continue
                assert len(used)==2
                c[tuple(sorted(used)),len(seen)]+=1
        return c


def check(arms):
    old=Graph(6)
    for i in range(4):
        old.join(i,i+1,-1)
    new=Graph(4)
    new.join(0,2,-1)
    new.join(1,3,-1)
    for j,(typ,pos) in enumerate(zip(arms,(0,1,3,4))):
        old.install(pos,5,typ,0,j)
        corner=0 if j<2 else 2
        new.install(corner,corner+1,typ,int(j in (0,3)),j)
    assert len(old.adj)==len(new.adj)
    degrees=[len(record) for record in new.adj]
    assert min(degrees)>=2
    assert degrees.count(2)==int(arms[3] in ("D","2n","2a"))
    assert all(d>=3 for d in degrees[:4])
    new_cycles=new.crossing({0,1,2,3})
    assert new_cycles==old.crossing({5})
    assert len({key[0] for key in new_cycles})==6
    return sum(new_cycles.values()),len(new.adj),degrees.count(2)


if __name__=="__main__":
    assert __debug__
    budget=Counter()
    total=largest=0
    W=("0n","0a","1n","1a")
    kinds=W+("D","2n","2a")
    for arms in product(W,kinds,kinds,kinds):
        count,n,k=check(arms)
        total+=count
        largest=max(n,largest)
        budget[k]+=1
    print("lead and terminal-incidence assignments",sum(budget.values()))
    print("no bivalent",budget[0],"one bivalent",budget[1])
    print("largest ladder order",largest)
    print("crossing cycles compared in each realization",total)
    print("all six arm pairs, lengths and multiplicities agree")
