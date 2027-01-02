"""Construct and check the actual cycles and independent sections in LadderLoss."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(6419)
out=Counter()


def greedy(g,p):
    ix={x:i for i,x in enumerate(p)}
    pool=[]
    for x,y in g.edges():
        if x in ix and y in ix and abs(ix[x]-ix[y])>1:
            a,b=sorted([ix[x],ix[y]])
            pool.append((a,b,[p[a],p[b]]))
    for component in nx.connected_components(g.subgraph(set(g)-ix.keys())):
        contacts=sorted(ix[v] for v in nx.node_boundary(g,component))
        a,b=contacts[0],contacts[-1]
        u=next(v for v in g[p[a]] if v in component)
        v=next(v for v in g[p[b]] if v in component)
        pool.append((a,b,[p[a],*nx.shortest_path(g.subgraph(component),u,v),p[b]]))
    last=0
    chosen=[]
    while last<len(p)-1:
        a,b,route=max((e for e in pool if e[0]<max(1,last)),key=lambda x:x[1])
        assert b>last
        chosen.append((a,b,route))
        last=b
    if len(chosen)<2:
        assert nx.has_path(g,p[0],p[-1])
        return
    C=nx.Graph()
    tips=set()
    arcs=[]
    cur=0
    for i,(a,b,r) in enumerate(chosen):
        nx.add_path(C,r)
        if i:
            lo=a
            hi=chosen[i-1][1]
            arc=p[lo:hi+1]
            assert len(arc)>=2
            nx.add_path(C,p[cur:lo+1])
            cur=hi
            tips.update([arc[0],arc[-1]])
            arcs.append(arc)
    nx.add_path(C,p[cur:])
    assert nx.is_connected(C) and all(C.degree(v)==2 for v in C)
    assert set(p)&set(C)>=tips
    n=len(arcs)
    C.remove_edges_from([(p[0],p[1]),(p[-1],p[-2])])
    rails=list(nx.connected_components(C))
    assert len(rails)==2
    for a in arcs:
        assert not set(a[1:-1])&set(C)
        assert (a[0] in rails[0]) != (a[-1] in rails[0])
    off=set(g)-set(p)-set(C)
    outside=list(nx.connected_components(g.subgraph(off)))
    held=set()
    for q in arcs:
        private=set(q)
        for part in outside:
            ends=set(nx.node_boundary(g,part))
            if ends<=set(q) and ends&set(q[1:-1]):
                private.update(part)
        assert held.isdisjoint(private-{q[0],q[-1]})
        held.update(private)
        test=g.subgraph(private).copy()
        if len(q)>2 and test.has_edge(q[0],q[-1]):
            test.remove_edge(q[0],q[-1])
        assert max(map(len,nx.all_simple_paths(test,q[0],q[-1])))==len(q)
        for v in private-set(q):
            assert test.degree(v)==g.degree(v)
        out["greedy_rungs"]+=1
    out["greedy_cycles"]+=1


for g in nx.graph_atlas_g():
    if 4<=len(g)<=7 and g.size()<=12 and nx.is_biconnected(g):
        a,b=rng.sample(list(g),2)
        p=max(nx.all_simple_paths(g,a,b),key=len)
        greedy(g,p)


# Large ladders with coincident tips. At a tie the consecutive rungs
# in their P order meet on the side which has zero joining length.
def exercise(n,prob):
    rails=[[],[]]
    tips=[{},{}]
    rank={}
    side={}
    g=nx.Graph()
    def add(s):
        x=(s,len(rails[s]))
        side[x]=s
        rails[s].append(x)
        return x
    for s in (0,1):
        for i in range(1,n+1):
            if i>1 and s==i%2 and rng.random()<prob:
                out["ties"]+=1
            else:
                add(s)
                if rng.random()<.4:
                    add(s)
            tips[s][i]=rails[s][-1]
        nx.add_path(g,rails[s])
        r=0
        for v in rails[s]:
            while r<n and tips[s][r+1]==v:
                r+=1
            rank[v]=r
    def track(s,x,y):
        i,j=x[1],y[1]
        assert side[x]==side[y]==s
        assert i<=j,(s,x,y)
        return rails[s][i:j+1]
    def merge(*parts):
        p=list(parts[0])
        for m in parts[1:]:
            assert m[0]==p[-1]
            p.extend(m[1:])
        return p
    g.add_edge(rails[0][0],rails[1][0])
    g.add_edge(rails[0][-1],rails[1][-1])
    rung={}
    A=[]
    for i in range(1,n+1):
        inside=[('u',i,v) for v in range(rng.randint(1,12))]
        for v in inside:
            rank[v]=i
        rung[i]=[tips[0][i],*inside,tips[1][i]]
        nx.add_path(g,rung[i])
        q=rung[i][::1 if i%2==0 else -1]
        if not A:
            A=q
        else:
            A=merge(A,track(i%2,A[-1],q[0]),q)
    assert nx.is_simple_path(g,A)
    loc={v:k for k,v in enumerate(A)}
    nodes=list(g)
    # A genuine extra component per entry. Some entries touch the
    # ladder many times and can be designated at several rungs.
    ranges=[]
    deep=[]
    steps={}
    for m in range(45):
        w=('join',m)
        left=rng.randrange(n+1)
        right=min(n,left+rng.choice([3,12,19,25,n]))
        sample=[v for v in nodes if left<=rank[v]<=right]
        if len(sample)<2:
            continue
        anchors=rng.sample(sample,min(len(sample),rng.randint(2,9)))
        g.add_edges_from((w,v) for v in anchors)
        low=min(anchors,key=rank.get)
        high=max(anchors,key=rank.get)
        a,b=rank[low],rank[high]
        if b-a>=12:
            deep.append((a+6,b-6,(low,w,high)))
        for v in anchors:
            if v in side:
                continue
            i=v[1]
            for u in anchors:
                if u in rung[i]:
                    continue
                j=rung[i].index(v)
                delta=min(j,len(rung[i])-1-j)
                if i not in steps or steps[i][2]<delta:
                    steps[i]=(a,b,delta,(v,w,u))
    cover=set()
    # Make the finite union irredundant by testing deletion one at a time.
    for a,b,_ in deep:
        cover.update(range(a,b+1))
    for e in deep[:]:
        if set().union(*(set(range(a,b+1)) for a,b,p in deep if p!=e[2]))==cover:
            deep.remove(e)
    shallow=[(a,b,step) for i,(a,b,d,step) in steps.items() if i not in cover]
    intervals=[(a-6,b+6,step) for a,b,step in deep]
    assert max((sum(a<=i<=b for a,b,p in shallow) for i in range(n+1)))<=23

    def portion(v,j):
        if v in side:
            assert j==side[v]
            return [v]
        q=rung[v[1]][::1 if j==0 else -1]
        return q[:q.index(v)+1]
    def boundary(s,j):
        if j<=0:
            return rails[s][0]
        if j>n:
            return rails[s][-1]
        return tips[s][j]
    def stitch(rows,isdeep):
        colors=[]
        for a,b,step in sorted(rows):
            pool=next((color for color in colors if color[-1][1]+16<a),None)
            if pool is None:
                pool=[]
                colors.append(pool)
            pool.append((a,b,step))
        assert len(colors)<=(58 if isdeep else 391)
        for color in colors:
            p=[[rails[0][0]],[rails[1][0]]]
            for a,b,(v,w,u) in color:
                lo=[boundary(s,a-4) for s in (0,1)]
                hi=[boundary(s,b+4) for s in (0,1)]
                if isdeep:
                    s=side.get(v,rng.randrange(2))
                    t=side.get(u,rng.randrange(2))
                    i=next(i for i in (a+3,a+4) if i%2==1-s)
                    j=next(j for j in (b-4,b-3) if j%2==t)
                    z=tips[1-s][i]
                    zz=tips[1-t][j]
                    q=A[loc[z]:loc[zz]+1]
                    assert all(set(rung[l])<=set(q) for l in range(a+6,b-5))
                    other=merge(track(1-s,lo[1-s],z),q,track(1-t,zz,hi[1-t]))
                    out["exchanges"]+=s!=t
                else:
                    s=side[u] if u in side else next(j for j in (0,1)
                                            if tips[j][v[1]]!=tips[j][u[1]])
                    t=s
                    other=track(1-s,lo[1-s],hi[1-s])
                    if portion(u,s)[0][1]<portion(v,s)[0][1]:
                        v,u=u,v
                left,right=portion(v,s),portion(u,t)
                main=merge(track(s,lo[s],left[0]),left,[v,w,u],right[::-1],
                           track(t,right[0],hi[t]))
                for k in range(2):
                    j=side[p[k][-1]]
                    p[k]=merge(p[k],track(j,p[k][-1],lo[j]),main if j==s else other)
                out["deep" if isdeep else "shallow"]+=1
            for i in (0,1):
                s=side[p[i][-1]]
                p[i]=merge(p[i],track(s,p[i][-1],rails[s][-1]))
            cycle=p[0]+p[1][::-1]
            assert len(cycle)==len(set(cycle)) and nx.is_simple_path(g,cycle)
            assert g.has_edge(cycle[-1],cycle[0])
            out["modified_cycles"]+=1
            out["multiple_steps"]+=len(color)>1
    stitch(intervals,True)
    stitch(shallow,False)
    out["ladders"]+=1


for n in (25,45,90,175):
    for prob in (0,.4,1):
        for _ in range(10):
            exercise(n,prob)

# Literal quadratic longest-path obstruction when the z term is omitted.
for n in (4,8,16,32,64):
    q=4*n+1
    costs=[1]+[q]*n+[1]
    cycles=[costs[i]+costs[j]+2*(j-i) for i,j in combinations(range(n+2),2)]
    assert all(c & (c-1) for c in cycles)
    assert max(cycles)<=10*n and n*q>4*n*n
    out["quadratic_cycles"]+=len(cycles)
assert min(out.values())>0
print(dict(sorted(out.items())))
