"""A compressed physical graph check for six-terminal surgery with all fusion choices.

An interval edge [a,b] denotes a path of length a with b-a private triangle
detours on disjoint interior edges. Its internal cycles are only triangles.
Parallel macro edges stand for internally disjoint physical paths.
"""
from itertools import permutations,product


class Network:
    def __init__(self):
        self.links=[]
        self.n=0

    def vertex(self):
        v=self.n
        self.n+=1
        return v

    def edge(self,u,v,a=1,b=None):
        b=a if b is None else b
        assert a>=1 and b>=a and (a==b or 2*(b-a)+1<=a)
        self.links.append((u,v,a,b))

    def order(self):
        return self.n+sum(b-1 for _,_,a,b in self.links)

    def collar(self,u):
        root,merge,x,y,side=[self.vertex() for _ in range(5)]
        self.edge(root,x)
        self.edge(root,y)
        self.edge(x,side)
        self.edge(side,merge)
        self.edge(y,merge,2)
        self.edge(x,y,3)
        self.edge(merge,u)
        return root,x,y,side


def donor(name,k):
    g=Network()
    a,b=g.vertex(),g.vertex()
    if name=='A':
        g.edge(a,b,3*k//2-8)
        g.edge(a,b,3*k-8,4*k-6)
    else:
        g.edge(a,b,5*k//2-8)
        u,v=g.vertex(),g.vertex()
        g.edge(a,u)
        g.edge(v,b)
        g.edge(u,v,13*k-11)
        g.edge(u,v,15*k-10,16*k-8)
    return g,(g.collar(a),g.collar(b))


def graph(A,B,deleted,joins):
    links=A.links+[(u+A.n,v+A.n,a,b) for u,v,a,b in B.links]
    maps=list(range(A.n+B.n))
    for i,j,h in joins:
        if h:links.append((i,j,1,1))
        else:
            y,x=maps[j],maps[i]
            maps=[x if t==y else t for t in maps]
    adj=[[] for v in maps]
    for i,(u,v,a,b) in enumerate(links):
        if u in deleted or v in deleted:continue
        u,v=maps[u],maps[v]
        assert u!=v
        adj[u].append((v,i,a,b))
        adj[v].append((u,i,a,b))
    return adj


def cycle_dyadics(adj):
    found=set()
    for start in range(len(adj)):
        def walk(v,used,enter,lo,hi):
            for w,e,a,b in adj[v]:
                if e==enter:continue
                if w==start and v!=start:
                    k=max(4,1<<(lo+a-1).bit_length())
                    while k<=hi+b:
                        found.add(k)
                        k*=2
                if w>start and w not in used:
                    walk(w,used|{w},e,lo+a,hi+b)
        walk(start,{start},-1,0,0)
    return found


def check(k):
    A,P=donor('A',k)
    B,Q=donor('B',k)
    scale=1<<(16*(A.order()+B.order())).bit_length()
    short=3*scale//4
    # The larger donor gets the shorter ear. Both shores become bridgeless.
    for g,ports,l in ((A,P,short+B.order()-A.order()),(B,Q,short)):
        g.edge(ports[0][3],ports[1][3],l)
    assert A.order()==B.order()
    j=lambda v:v+A.n
    seam=[(p[0],j(q[0]),1) for p,q in zip(P,Q)]
    assert not cycle_dyadics(graph(A,B,(),seam))
    cases=0
    for U,V,X,Y,target in ((A,A,P,P,8*k),(A,B,P,Q,16*k),(B,B,Q,Q,32*k)):
        for r,s in product(range(2),repeat=2):
            omitted=(X[r][0],Y[s][0]+U.n)
            left=(*X[r][1:3],X[1-r][0])
            right=tuple(x+U.n for x in (*Y[s][1:3],Y[1-s][0]))
            for perm in permutations(right):
                for flags in product(range(2),repeat=3):
                    g=graph(U,V,omitted,zip(left,perm,flags))
                    assert target in cycle_dyadics(g),(target,r,s,perm,flags)
                    cases+=1
    print('K',k,'equal physical orders',A.order(),'initial dyadics',0,
          'matched assemblies with specified dyadic',cases)


if __name__=='__main__':
    for k in (64,256,4096):check(k)
