"""Finite geometry checks for the aggregate occurrence argument.
Generates real recursive two-poles with leads, joins, wheels and dipoles.
No assertion of dyadic avoidance or of the analytic input.
"""
from itertools import count
from random import Random
from collections import Counter,defaultdict

rng = Random(930221)
cnt = Counter()


def simple(nbrs, start, target=None):
    def rec(path, edges):
        if path[-1] == target:
            yield tuple(path),tuple(edges)
            return
        if target is None and edges:
            yield tuple(path),tuple(edges)
        for nxt,e in nbrs[path[-1]]:
            if nxt not in path:
                yield from rec(path+[nxt],edges+[e])
    yield from rec([start],[])


def trace(route, methods):
    sites, edges = route
    P = [sites[0]]
    for u, v, e in zip(sites,sites[1:],edges):
        Q = methods[e]
        if Q[0] != u:
            Q = Q[::-1]
        assert Q[0] == u and Q[-1] == v
        P.extend(Q[1:])
    assert len(set(P)) == len(P)
    return P


def weight(route, weights):
    return sum(weights[e] for e in route[1])


def joint(X, Y):
    p,e = X
    q,f = Y
    assert p[-1] == q[0]
    return p+q[1:],e+f


def reverse(X):
    return X[0][::-1],X[1][::-1]


def sub(path, i, j):
    return path[0][i:j+1], path[1][i:j]


class Node:
    def __init__(self, depth, a, b, fresh, records):
        self.ends=(a,b)
        dipole = bool(depth and rng.random()<.27)
        if dipole:
            E=[(a,b),(a,b)]
        else:
            rim=[a,b]+[next(fresh) for _ in range(rng.randint(1,3))]
            hub=next(fresh)
            E=list(zip(rim[1:],rim[2:]+rim[:1]))+[(x,hub) for x in rim]

        adj=defaultdict(list)
        self.child=[]
        self.wires={key:[] for key in ["lo","hi","chosen"]}
        for j,(x,y) in enumerate(E):
            adj[x].append((y,j))
            adj[y].append((x,j))
            m=int((dipole and j==0) or (depth and rng.random()<.23))
            if m and rng.random()<.23:
                m=2
            if not m:
                for wires in self.wires.values():
                    wires.append([x,y])
                self.child.append([])
                continue
            parts=[x]
            old=x
            children=[]
            for k in range(m):
                # At raw poles a lead is compulsory. Inside allow both joins.
                need = not k and (dipole or x in (a,b))
                z=next(fresh) if need or rng.randrange(2) else old
                if z!=old:
                    parts.append(z)
                else:
                    cnt["identifications"] += 1
                end=(k==m-1 and not dipole and y not in (a,b) and rng.randrange(2))
                t=y if end else next(fresh)
                v=Node(depth-1,z,t,fresh,records)
                children.append(v)
                parts.append(v)
                old=t
            if old!=y:
                parts.append(y)
            self.child.append(children)
            for key,wires in self.wires.items():
                Q=[x]
                for item in parts[1:]:
                    if isinstance(item,int):
                        Q.append(item)
                    else:
                        Q.extend(item.path[key][1:])
                assert Q[0]==x and Q[-1]==y and len(Q)==len(set(Q))
                wires.append(Q)
        paths=list(simple(adj,a,b))
        tests=[P for v in adj for P in simple(adj,v)]
        d,p=([len(Q)-1 for Q in self.wires[key]] for key in ("lo","hi"))
        lo=min(paths,key=lambda P:weight(P,d))
        hi=max(paths,key=lambda P:weight(P,p))
        self.p=weight(hi,p)
        self.d=weight(lo,d)

        if dipole:
            arcs=paths
            pre=((a,),())
            post=((b,),())
        else:
            # Small rigid skeleton. Enumerate ordinary cycles.
            cycles=[]
            for P in tests:
                if len(P[0])<3:
                    continue
                for x,e in adj[P[0][-1]]:
                    if x==P[0][0]:
                        cycles.append((P[0],P[1]+(e,)))
            seq=max(cycles,key=lambda C:weight(C,d))
            V=set(seq[0])
            choices=[]
            for pole in (a,b):
                if pole in V:
                    choices.append([((pole,),())])
                else:
                    choices.append([P for P in tests if P[0][0]==pole and P[0][-1] in V
                                    and not V.intersection(P[0][:-1])])
            pre,post=next((A,B) for A in choices[0] for B in choices[1]
                          if set(A[0]).isdisjoint(B[0]))
            post=reverse(post)
            j=seq[0].index(pre[0][-1])
            V=seq[0][j:]+seq[0][:j]+(seq[0][j],)
            full=(V,seq[1][j:]+seq[1][:j])
            i=V.index(post[0][0])
            arcs=[sub(full,0,i),reverse(sub(full,i,len(V)-1))]
        path,spare=sorted(arcs,key=lambda T:weight(T,d))
        self.K=weight(path,d)+weight(spare,d)
        use=joint(joint(pre,path),post)
        self.path={"lo":trace(lo,self.wires["lo"]),
                   "hi":trace(hi,self.wires["hi"]),
                   "chosen":trace(use,self.wires["chosen"])}
        self.saved=trace(spare,self.wires["chosen"])
        assert len(self.saved)-1>=self.K/2
        assert 2*self.d<=self.K
        self.L=max(tests,key=lambda P:weight(P,d))
        self.lo_probe=trace(self.L,self.wires["lo"])

        self.hi_uses=[v for j in hi[1] for v in self.child[j]]
        self.m=max((v.p for v in self.hi_uses),default=0)
        star=p.copy()
        if self.m:
            j=next(j for j in hi[1] if any(v.p==self.m for v in self.child[j]))
            star[j]-=self.m
        best=max(tests,key=lambda P:weight(P,star))
        self.hi_probe=trace(best,self.wires["hi"])
        self.star=weight(best,star)
        self.k=len(best[1])
        cnt["dipoles" if dipole else "wheels"]+=1
        records.append(self)


for _ in range(150):
    nodes=[]
    root=Node(rng.randint(1,4),0,1,count(2),nodes)
    used_lo=set()
    used_hi=set()
    hidden=set()
    delta=0
    max_edges=set()
    tau=.17
    for v in nodes:
        for S,P in ((used_lo,set(v.lo_probe)-set(v.path["lo"])),
                    (used_hi,set(v.hi_probe)-set(v.path["hi"])),
                    (hidden,set(v.saved[1:-1]))):
            assert not S.intersection(P)
            S.update(P)
        left=v.p**(1+tau)-sum(w.p**(1+tau) for w in v.hi_uses)
        assert tau*v.p**tau*(v.p-v.m)<=left+1e-6
        delta+=left
        max_edges.update(v.hi_uses)
        assert len(set(v.hi_probe)-set(v.path["hi"]))>=v.star-(v.p-v.m)-v.k-1
    roots=sum(v.p**(1+tau) for v in nodes if v not in max_edges)
    assert abs(roots-delta)<1e-6
    cnt["trees"]+=1
    cnt["charged_nodes"]+=len(nodes)

for k in sorted(cnt):
    print(k,cnt[k])
