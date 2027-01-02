"""Three-scale adversary for contact folds. All lengths count unit edges.

A wire of price w encodes w-1 private vertices. --emit writes the literal
simple graph, one undirected edge per line after a vertex/edge count.
The default graph is Level 4. It has bivalent ordinary sites.
"""
from collections import deque
from itertools import combinations
from pathlib import Path
import argparse
import json
import networkx as nx


def dyadic(x):
    return x>=4 and not x & (x-1)


def addsets(a,b):
    return {x+y for x in a for y in b}


class Wires:
    def __init__(self):
        self.n=0
        self.links=[]
        self.arms=[]
        self.stars=[]
        self.low=[]
        self.bank=[]
        self.spine=[]

    def site(self):
        self.n+=1
        return self.n-1

    def path(self,x,y,n):
        assert n>=1 and x!=y
        self.links.append((x,y,n))

    def fan(self,x,y,lengths):
        for w in lengths:
            self.path(x,y,w)

    def triangles(self,x,y,p):
        # One price p-3 path with 3 separate independent unit options.
        # Starts of triangles are two steps from the earlier junction.
        assert p>=14
        start=x
        for _ in range(3):
            a,b=self.site(),self.site()
            self.path(start,a,2)
            self.fan(a,b,(1,2))
            start=b
        self.path(start,y,p-12)

    def arm(self,x,y,p,t):
        a,b=self.site(),self.site()
        self.triangles(x,a,17)  # minimum length 14
        self.path(a,b,8)
        self.triangles(a,b,t)   # remote alternative
        self.path(b,y,p-25)
        self.arms.append((x,y,a,b))

    def star(self,term,p,t,low=True):
        c=self.site()
        base=len(self.links)
        if low:
            b=self.site()
            self.path(term[0],b,7)
            self.path(b,term[1],8)
            self.low.append(b)
            term=list(term)+[b]
        for x in term:
            self.arm(c,x,p,t)
        self.stars.append((c,list(term),base,len(self.links)))

    def size(self):
        return self.n+sum(w-1 for _,_,w in self.links),sum(w for _,_,w in self.links)

    def literal(self):
        n=self.n
        for x,y,w in self.links:
            for _ in range(w-1):
                yield x,n,1
                x=n
                n+=1
            yield x,y,1
        assert n==self.size()[0]

    def write(self,filename):
        with Path(filename).open("w",encoding="ascii",newline="\n") as out:
            print(*self.size(),file=out)
            for x,y,w in self.literal():
                print(x,y,file=out)


def family(d,levels,mode="host"):
    g=Wires()
    if mode=="host":
        assert d>=128 and not d&(d-1) and 80*len(levels)+8<=d
        q=[g.site() for _ in range(d+1)]
        g.spine=q
        for x,y in zip(q,q[1:]):
            g.path(x,y,1)
        for i in (2,5):
            g.path(q[i],q[i+1],2)
        for i,(p,t) in enumerate(levels):
            g.star([q[8+80*i+14*j] for j in range(6)],p,t)
        n=d//32
        cur=q[0]
        g.bank=[cur]
        for j,opts in enumerate([(1,2)]+[(2,4)]*n+[(2,5)]*n):
            nxt=q[-1] if j==2*n else g.site()
            g.fan(cur,nxt,opts)
            cur=nxt
            g.bank.append(cur)
    elif mode=="fold":
        hubs=[g.site() for _ in range(6)]
        for p,t in levels:
            g.star(hubs,p,t)
    elif mode in ("high","owner"):
        assert len(levels)==1
        term=[g.site() for _ in range(7 if mode=="high" else 6)]
        g.star(term,*levels[0],low=mode=="owner")
    else:
        raise ValueError(mode)
    return g


def compress(links,protected=()):
    """Exact degree-two and parallel reduction. Collect INTERNAL cycle prices.

    Each remaining edge carries the set of terminal lengths of one network
    whose open part is disjoint from every other remaining edge network.
    Parallel merging stores the old cross cycles before taking a set union.
    """
    adj={}
    lengths=set()
    def insert(x,y,costs):
        assert x!=y
        adj.setdefault(x,{})
        adj.setdefault(y,{})
        if y in adj[x]:
            lengths.update(addsets(adj[x][y],costs))
            adj[x][y].update(costs)
        else:
            adj[x][y]=adj[y][x]=set(costs)
    for x,y,w in links:
        insert(x,y,{w})
    keep=set(protected)
    q=deque(x for x in adj if len(adj[x])<=2 and x not in keep)
    while q:
        v=q.popleft()
        if v not in adj or len(adj[v])>2 or v in keep:
            continue
        arms=adj.pop(v)
        for x in arms:
            del adj[x][v]
        if len(arms)==2:
            x,y=arms
            insert(x,y,addsets(arms[x],arms[y]))
        q.extend(x for x in arms if x not in keep and len(adj[x])<=2)
    return adj,lengths


def all_cycles(g, literal=False, verify=False,split=True):
    n,e=g.size()
    if literal and verify:
        a=nx.Graph()
        a.add_edges_from((u,v) for u,v,_ in g.literal())
        assert len(a)==n and a.number_of_edges()==e and nx.number_of_selfloops(a)==0
        assert nx.is_connected(a) and nx.is_biconnected(a)
        assert all(min(a.degree(x),a.degree(y))<=3 for x,y in a.edges)
    protected = [g.spine[0],g.spine[-1]] if g.spine and split else []
    adj,out=compress(g.literal() if literal else g.links,protected)
    residue=nx.Graph()
    residue.add_edges_from((x,y) for x in adj for y in adj[x])
    if protected:
        a,b=protected
        # Delete the compressed bank edge. Each residual a,b path crosses
        # exactly the ordinary blocks on the unique block-tree route.
        if residue.has_edge(a,b):
            residue.remove_edge(a,b)
            if nx.has_path(residue,a,b):
                t=nx.Graph()
                parts=list(nx.biconnected_components(residue))
                for i,part in enumerate(parts):
                    t.add_edges_from((~i,v) for v in part)
                order=nx.shortest_path(t,a,b)
                active=adj[a][b]
                for i in range(1,len(order),2):
                    choices=set()
                    block=residue.subgraph(parts[~order[i]])
                    for path in nx.all_simple_paths(block,order[i-1],order[i+1]):
                        partial={0}
                        for x,y in zip(path,path[1:]):
                            partial=addsets(partial,adj[x][y])
                        choices.update(partial)
                    assert choices
                    active=addsets(active,choices)
                out.update(active)
    for cycle in nx.simple_cycles(residue):
        prices={0}
        for x,y in zip(cycle,cycle[1:]+cycle[:1]):
            prices=addsets(prices,adj[x][y])
        out.update(prices)
    return out


def menus(g,labels):
    """Actual proper price sets. All true labels remain during reduction."""
    adj,_=compress(g.links,labels)
    base=nx.Graph()
    base.add_edges_from((x,y) for x in adj for y in adj[x])
    result={}
    for x,y in combinations(labels,2):
        sub=base.subgraph((set(base)-set(labels))|{x,y})
        ans=set()
        for path in nx.all_simple_paths(sub,x,y):
            costs={0}
            for u,v in zip(path,path[1:]):
                costs=addsets(costs,adj[u][v])
            ans.update(v for v in costs if v>=2)
        result[x,y]=ans
    return result


def info(g, literal=False):
    cs=all_cycles(g,literal=literal,verify=literal)
    low=g.size()[0]-g.n
    deg=[0]*g.n
    for x,y,w in g.links:
        deg[x]+=1
        deg[y]+=1
    return {"n":g.size()[0],"e":g.size()[1],"bivalents":low+deg.count(2),
            "cycle_prices":len(cs),"largest_cycle":max(cs),
            "dyadics":sorted(p for p in cs if dyadic(p))}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--mode",choices=["host","fold","owner","high"],default="host")
    p.add_argument("--emit",help="write the expanded edge list")
    p.add_argument("--literal",action="store_true",help="check the expanded graph")
    p.add_argument("--three",action="store_true",help="use all three scales")
    args=p.parse_args()
    levels=[(256,1024),(2048,8192),(16384,65536)] if args.three else [(128,1024)]
    g=family(256 if args.three else 128,levels,args.mode)
    if args.emit:
        g.write(args.emit)
    print(json.dumps(info(g,args.literal),sort_keys=True))
