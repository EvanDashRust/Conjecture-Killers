"""Physical double-seam control with two long disjoint proper rails."""
from collections import deque

def edge(x,y):
    return (min(x,y),max(x,y))

def build(n):
    U=lambda i,j:4*i+2*j
    V=lambda i,j:4*i+2*j+1
    F=set()
    for i in range(n):
        for j in (0,1):
            F.update(edge(U(i,j),V(i,k)) for k in (0,1))
            F.add(edge(V(i,j),U((i+1)%n,j)))
    marks={edge(V(n-1,j),U(0,j)) for j in (0,1)}
    K=[U(0,0),V(0,0),U(0,1),V(n-1,1),U(n-1,0),V(n-1,0)]
    rails=[[v for i in range(n) for v in (U(i,j),V(i,j))] for j in (0,1)]
    rails[0]=rails[0][1:-1]
    return F,marks,K,rails

def cycle_edges(order):
    return {edge(x,y) for x,y in zip(order,order[1:]+order[:1])}

def hex_and_ears_spectrum(K,rails):
    # Suppress all degree-two inner sites of each ear, retaining physical cost.
    adj={v:[] for v in K}
    edges=[(x,y,1) for x,y in zip(K,K[1:]+K[:1])]
    edges.extend((p[0],p[-1],len(p)-1) for p in rails)
    for i,(x,y,w) in enumerate(edges):
        adj[x].append((y,w,i));adj[y].append((x,w,i))
    lengths=set()
    for s in K:
        stack=[(s,{s},set(),0)]
        while stack:
            v,seen,used,cost=stack.pop()
            for w,weight,i in adj[v]:
                if i in used:continue
                if w==s:lengths.add(cost+weight)
                elif w not in seen:stack.append((w,seen|{w},used|{i},cost+weight))
    return lengths

def brute_pairs(n):
    F,marks,K,_=build(n);A=set(K[:3]);B=set(K[3:])
    adj={v:[] for v in range(4*n)}
    for u,v in F-marks:adj[u].append(v);adj[v].append(u)
    paths=[]
    for s in A:
        stack=[(s,(s,),1<<s)]
        while stack:
            v,path,mask=stack.pop()
            for x in adj[v]:
                if mask&(1<<x) or x in A:continue
                p=path+(x,);m=mask|(1<<x)
                if x in B:paths.append((p,m))
                else:stack.append((x,p,m))
    lengths=set();sums=set();pairs=0
    for i,(a,x) in enumerate(paths):
        for b,y in paths[:i]:
            if x&y:continue
            pairs+=1;sums.add(len(a)+len(b)-2)
            lengths.update(hex_and_ears_spectrum(K,[a,b]))
    expected={6,2*n,2*n+2,2*n+4,4*n-2,4*n}
    assert sums=={4*n-4} and lengths==expected
    return n,len(paths),pairs,sorted(sums),sorted(lengths)

def check(n):
    F,marks,K,rails=build(n)
    adj={v:set() for v in range(4*n)}
    for u,v in F:
        assert u!=v
        adj[u].add(v);adj[v].add(u)
    assert all(len(nbr)==3 for nbr in adj.values())
    assert len(set(K))==len(K) and cycle_edges(K)<=F
    assert not set(rails[0])&set(rails[1])
    H=cycle_edges(K)
    for rail in rails:
        assert len(rail)==len(set(rail)) and set(rail[1:-1]).isdisjoint(K)
        assert rail[0] in K and rail[-1] in K
        edges={edge(x,y) for x,y in zip(rail,rail[1:])}
        assert edges<=F-marks
        H.update(edges)
    h_adj={v:set() for e in H for v in e}
    for x,y in H:h_adj[x].add(y);h_adj[y].add(x)
    # Every cycle meets K. DFS from every K site, only accepting genuine returns.
    lengths=set()
    for s in K:
        stack=[(s,(s,))]
        while stack:
            v,path=stack.pop()
            for w in h_adj[v]:
                if w==s and len(path)>=3:lengths.add(len(path))
                elif w not in path:stack.append((w,path+(w,)))
    lens_marked=[]
    for s,t in sorted(marks):
        queue=deque([s]);dist={s:0}
        while queue:
            u=queue.popleft()
            for v in adj[u]:
                if edge(u,v) not in marks and v not in dist:
                    dist[v]=dist[u]+1;queue.append(v)
        lens_marked.append(dist[t]+1)
    assert min(lens_marked)==2*n
    assert not any(h>=4 and h&(h-1)==0 for h in lengths)
    square=[4,5,6,7]
    assert cycle_edges(square)<=F-marks
    # Genuine failed one-site preparation with one other site removed, r=6.
    v,z=4*(n-1)+1,4*(n-1)+3
    queue=deque([v]);ball={v:0}
    while queue:
        x=queue.popleft()
        if ball[x]==21:continue
        for y in adj[x]:
            if y not in ball:ball[y]=ball[x]+1;queue.append(y)
    component={0};queue=deque([0])
    while queue:
        x=queue.popleft()
        for y in adj[x]:
            if y in ball and y not in (v,z) and y not in component:
                component.add(y);queue.append(y)
    assert not component.intersection((4*(n-1),4*(n-1)+2))
    assert {edge(x,y) for x in (v,z) for y in adj[x] if y in component}==marks
    return n,4*n,sorted(marks),len(K),lens_marked,[len(a)-1 for a in rails],sorted(lengths),square

if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 48
    print('n, order, marked edges, cap length, shortest single-mark lengths, proper rail lengths, H spectrum, external square')
    print(check(n))
    print('EXHAUSTIVE small controls: n, proper paths, disjoint pairs, joint costs, union of every K-plus-pair spectrum')
    for m in (3,4,5):print(brute_pairs(m))
