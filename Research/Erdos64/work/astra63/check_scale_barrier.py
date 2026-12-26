"""Finite controls for scale_support_barrier.md and scale_cover_barrier.md.

Standard library only. The full covers of order N*2^r used in the
arbitrary-girth proof are *not* enumerated at that large order.
"""
from collections import deque,Counter
from itertools import combinations,product
from math import log


def graph(n, edges):
    G=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and b not in G[a]
        G[a].add(b)
        G[b].add(a)
    return G


def edges(G):
    return [(i,j) for i,S in enumerate(G) for j in sorted(S) if i<j]


def circulant(m):
    return graph(2*m,((i,m+(i+j)%m) for i in range(m) for j in (-1,0,1)))


def petersen():
    return graph(10,[(i,(i+1)%5) for i in range(5)]+[(i,5+i) for i in range(5)]+
                 [(i+5,5+(i+2)%5) for i in range(5)])


def remove(G,q):
    rem=[v for v in range(len(G)) if v!=q]
    idx={v:i for i,v in enumerate(rem)}
    H=graph(len(rem),[(idx[i],idx[j]) for i,j in edges(G) if q not in (i,j)])
    return H,tuple(idx[v] for v in sorted(G[q]))


def shortest(G,s,t,avoid=None):
    q=deque([(s,[s])])
    used={s} if avoid is None else {s,avoid}
    while q:
        v,P=q.popleft()
        if v==t:return P
        for w in sorted(G[v]-used):
            q.append((w,P+[w]))
            used.add(w)
    return None


def three_connected(G):
    # Articulation search after each single deletion using an iterative DFS.
    n=len(G)
    for removed in range(n):
        root=int(removed==0)
        low={root:0}
        seen={root:0}
        parent={root:None}
        stack=[(root,iter(G[root]))]
        while stack:
            v,it=stack[-1]
            w=next(it,None)
            if w is None:
                stack.pop()
                u=parent[v]
                if u is not None:
                    if u!=root and low[v]>=seen[u]:return False
                    low[u]=min(low[u],low[v])
            elif w!=removed and w!=parent[v]:
                if w in seen:
                    low[v]=min(low[v],seen[w])
                else:
                    parent[w]=v
                    low[w]=seen[w]=len(seen)
                    stack.append((w,iter(G[w])))
        if len(seen)!=n-1 or list(parent.values()).count(root)>1:return False
    return True


def girth(G):
    best=len(G)+1
    for s in range(len(G)):
        d={s:0};parent={s:None}; todo=deque([s])
        while todo:
            v=todo.popleft()
            for w in G[v]:
                if w not in d:
                    d[w]=d[v]+1
                    parent[w]=v
                    todo.append(w)
                elif w!=parent[v]:
                    best=min(best,d[w]+d[v]+1)
    return best


def voltage(G):
    E=edges(G)
    tree=set()
    seen={0}
    order=[0]
    for v in order:
        for w in sorted(G[v]-seen):
            order.append(w);seen.add(w);tree.add(tuple(sorted((v,w))))
    assert len(order)==len(G)
    tags={}
    r=0
    for e in E:
        tags[e]=0 if e in tree else 1<<r
        if tags[e]:r+=1
    return tags,r


def lift(G):
    tags,r=voltage(G)
    n=len(G)
    return graph(n*(1<<r),((u+n*j,v+n*(j^s)) for (u,v),s in tags.items() for j in range(1<<r)))


def rank(nums):
    pivots={}
    for x in nums:
        while x:
            i=x.bit_length()
            if i not in pivots:
                pivots[i]=x
                break
            x^=pivots[i]
    return len(pivots)


def nullity(G):
    return len(G)-rank(sum(1<<i for i in S|{j}) for j,S in enumerate(G))


def rho(G):
    # Orthogonality measured directly on a basis of even-cardinality cycles.
    tags,r=voltage(G)
    E=edges(G)
    tree=graph(len(G),[e for e in E if tags[e]==0])
    B=[]; odd=None
    for k,(v,w) in enumerate(E):
        if not tags[v,w]:continue
        P=shortest(tree,v,w)
        x=(1<<k)|sum(1<<E.index(tuple(sorted(e))) for e in zip(P,P[1:]))
        if x.bit_count()%2:
            if odd is None:odd=x;continue
            x^=odd
        B.append(x)
    assert len(B)==r-int(odd is not None)
    return rank(sum(((x&y).bit_count()%2)<<i for i,y in enumerate(B)) for x in B)


def substitute(G,Q,ports):
    inport={(v,w):p for v,adj in enumerate(G) for w,p in zip(sorted(adj),ports)}
    n=len(Q)
    internal=[(v*n+i,v*n+j) for v in range(len(G)) for i,j in edges(Q)]
    joins=[(v*n+inport[v,w],w*n+inport[w,v]) for v,w in edges(G)]
    return graph(n*len(G),internal+joins),inport


def price_menu(G,x,y,bound):
    first={}
    def visit(P):
        v=P[-1]
        if v==y:
            first.setdefault(len(P)-1,P)
        elif len(P)<=bound:
            for z in sorted(G[v]-set(P)):visit(P+[z])
    visit([x])
    return first


def test_graphs():
    K=graph(4,combinations(range(4),2))
    for G in [K,circulant(3),circulant(5)]:
        H=lift(G)
        assert three_connected(G) and three_connected(H)
        assert girth(H)==2*girth(G)
        assert nullity(H)*len(G)<=nullity(G)*len(H)
        print('base, cover, new girth, old and new nullities',len(G),len(H),girth(H),nullity(G),nullity(H))
    assert nullity(circulant(257))==1
    P,ports=remove(petersen(),0)
    assert three_connected(petersen())
    transits={p:max(price_menu(P,*p,9))+1 for p in combinations(ports,2)}
    assert set(transits.values())=={8}
    Q,act=remove(circulant(5),2)
    assert all(v in Q[u] for u,v in [(0,4),(0,5),(1,4),(1,5)])
    R,links=substitute(K,P,ports)
    G,_=substitute(R,Q,act)
    assert len(G)==324 and three_connected(G)
    assert all(len(S)==3 for S in G)
    assert rho(G)>=len(R)*rho(Q)
    print('transit orders',transits,'nested control',len(G),'ranks',rho(G),len(R)*rho(Q))

def physical_covers():
    # Use a genuine girth-eight body here. Labels 1 through 9 of the
    # Petersen part become internal indices 0 through 8 after deletion.
    H=lift(circulant(3))
    Q,ports=remove(H,0)
    n=len(Q)
    options={}
    for i,j in combinations(ports,2):
        choices=price_menu(Q,i,j,13)
        k=next(a for a in sorted(choices) if a+2 in choices)
        options[i,j]=(choices[k],choices[k+2])
        options[j,i]=tuple(x[::-1] for x in options[i,j])
    M=graph(4,combinations(range(4),2))
    P,sites=remove(petersen(),0)
    R,J=substitute(M,P,sites)
    G,I=substitute(R,Q,ports)
    assert all(len(x)==3 for x in G)
    cycles={():[9,7,5,8,6,1,2,3,4],
            (1,4):[9,6,1,2,3,4], (1,5):[8,6,1,2,7,5], (4,5):[9,7,5,8,3,4]}
    def shape(T,v,bit):
        addresses={J[v,w]+1:w for w in T[v]}
        seq=cycles[tuple(sorted(addresses)) if len(addresses)==2 else ()]
        spare=next(i for i in seq if i not in addresses)
        result=[]
        stubs={}
        for k,i in enumerate(seq):
            center=9*v+i-1
            left=9*v+seq[k-1]-1
            right=9*v+seq[(k+1)%len(seq)]-1
            transit=options[I[center,left],I[center,right]][bit if i==spare else 0]
            result.extend(n*center+x for x in transit)
            if i in addresses:
                w=addresses[i]
                third=I[center,9*w+J[w,v]]
                tail=min((shortest(Q,third,x) for x in transit),key=len)
                assert not set(tail[:-1])&set(transit)
                stubs[w]=[n*center+x for x in tail]
        assert len(result)==len(set(result))
        assert len(result)%2==len(T[v])%2
        return result,stubs
    def walk(T,marks):
        used=[v for v in range(4) if T[v]]
        parts={v:shape(T,v,marks[v]) for v in used}
        def visit(v,parent):
            cycle,stubs=parts[v]
            if parent is not None:
                t=cycle.index(stubs[parent][-1])
                cycle=cycle[t:]+cycle[:t]
            starts={s[-1]:w for w,s in stubs.items() if w!=parent}
            out=[]
            for x in cycle:
                out.append(x)
                if x in starts:
                    w=starts[x]
                    link=stubs[w][::-1]+parts[w][1][v]
                    out+=link[1:]
                    out+=visit(w,v)[1:]
                    out+=link[-2::-1]
            out.append(cycle[0])
            return out
        P=visit(used[0],None)
        assert P[0]==P[-1] and all(x in G[y] for x,y in zip(P,P[1:]))
        L=len(P)-1
        assert L%2==0 and len(set(P))<L
        assert len({(v,i%2) for i,v in enumerate(P[:-1])})==L
        return L
    labels=Counter()
    for t in (2,3,4):
        for E in combinations(edges(M),t-1):
            T=graph(4,E)
            if sum(bool(X) for X in T)!=t:continue
            # With <=3 edges and exactly one more used vertex this is a tree.
            used=[i for i,X in enumerate(T) if X]
            costs=[]
            for z in product(range(2),repeat=t):
                length=walk(T,dict(zip(used,z)))
                costs.append(length)
                assert length==costs[0]+2*sum(z)
                labels[t]+=1
            assert len(set(costs))==t+1
    print('girth-eight cell model, physical order',len(G),'lifted cycles checked',dict(labels))


def scales():
    gamma=log(8)/log(9)
    total=0
    for b in (513, 5131, 9*2**23-1):
        for k in (32,64,128,512,2048):
            top=1<<k
            if top<32*b:continue
            nmax=top*3
            old=0
            for i in range(k+1):
                p=1<<i
                if p<32*b:continue
                h=0
                while b*9**(h+1)<=p//32:h+=1
                mass=b*9**h
                t=(5*p)//(2*mass)
                if p==top:t-=(t-2)%4
                n=mass*t
                assert 78<=t<720 and 19*p<8*n<=20*p and old<n<=nmax
                assert n*49*25>29*p*100
                if h>=8:assert t*b*8**h<p
                old=n
                total+=1
    print('symbolic scale and rounding tests',total)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    test_graphs()
    physical_covers()
    scales()
