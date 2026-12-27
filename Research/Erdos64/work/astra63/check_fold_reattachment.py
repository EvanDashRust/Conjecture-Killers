"""Synthetic check of fold_reattachment.md on a degree-relaxed exterior.

Long simple strings and a series of known chambers are represented by
their exact integer intervals. The one-port deficit count is NOT assumed.
No graph enumeration is used.
"""
from itertools import combinations, product
from collections import deque


def put(g,x,y,a=1,b=None):
    b = a if b is None else b
    assert x!=y and x not in g.get(y,{}) and 1<=a<=b
    g.setdefault(x,{})[y]=g.setdefault(y,{})[x]=(a,b)


def put_path(g,x,y,n):
    # Use plain edges at named physical positions of the exterior.
    for i in range(1,n):
        z=max(g)+1
        put(g,x,z)
        x=z
    put(g,x,y)


def copy(g):
    return {x:dict(row) for x,row in g.items()}


def induced(g,remove):
    return {x:{y:w for y,w in row.items() if y not in remove}
            for x,row in g.items() if x not in remove}


def connected(g):
    base=next(iter(g))
    seen={base}
    todo=[base]
    while todo:
        for x in g[todo.pop()]:
            if x not in seen:
                seen.add(x);todo.append(x)
    return len(seen)==len(g)


def two_connected(g):
    return connected(g) and all(connected(induced(g,{z})) for z in g)


def allpaths(g,x,y):
    todo=[((x,),0,0)]
    while todo:
        p,a,b=todo.pop()
        if p[-1]==y:
            yield p,a,b
        else:
            for z,(i,j) in g[p[-1]].items():
                if z not in p:
                    todo.append((p+(z,),a+i,b+j))


def expanded_paths(g,x,y):
    return {n for _,a,b in allpaths(g,x,y) for n in range(a,b+1)}


def ispower(n):
    return n>=4 and not (n&(n-1))


def intervals(g):
    # Canonical start and orientation. Return all physical cycle intervals.
    out=set()
    for x in g:
        todo=[((x,),0,0)]
        while todo:
            p,a,b=todo.pop()
            for z,(i,j) in g[p[-1]].items():
                if z==x and len(p)>=3 and p[1]<p[-1]:
                    out.add((a+i,b+j))
                if z>x and z not in p:
                    todo.append((p+(z,),a+i,b+j))
    return out


def check(g,name):
    assert two_connected(g),name
    lengths=intervals(g)
    assert lengths
    for a,b in lengths:
        D=1<<max(2,(a-1).bit_length())
        assert D>b, (name,a,b,D)
    print(name, 'macro order',len(g),'distinct cycle intervals',len(lengths),
          'largest physical cross cycle',max(b for _,b in lengths))


def seven():
    # Its three bivalents are 0,1,2.
    g={}
    for a,b in [(0,5),(0,6),(1,3),(1,6),(2,4),(2,5),(3,4),(3,6),(4,5)]:
        put(g,a,b)
    return g


def triangle():
    g={}
    for i in range(3):put(g,i,(i+1)%3)
    return g


def base():
    g=seven()
    check(g,'seven')
    check(triangle(),'triangle')
    assert all(expanded_paths(g,0,j)==set(range(2,7)) for j in (1,2))
    # a-to-h contains 62 copies of the seven, two triangles,
    # 65 ordinary joining edges, and 31 extra subdivisions.
    prices={65+31}
    for piece,count in ((g,62),(triangle(),2)):
        options=expanded_paths(piece,0,1)
        for _ in range(count):
            prices={a+b for a in prices for b in options}
    assert prices==set(range(222,473))
    return min(prices),max(prices)


def bundle(g,lead):
    # One ordinary lead of 'lead' edges and four parallel paths of length 3.
    c=max(g)+1
    g[c]={}
    put_path(g,2,c,lead)
    out=max(g)+1
    g[out]={}
    for _ in range(4):
        put_path(g,c,out,3)
    return out


def example():
    a,b=base()
    q,w=1,0
    R=seven()
    y=bundle(R,23)
    z=bundle(R,7)
    N=max(R)+1
    v,h,k,p,r,c,d,f,l,g=N,N+1,N+2,N+3,N+4,N+5,N+6,N+7,N+8,N+9
    T={}
    # Two three-edge ways from v to h. h-k is the large series.
    for x1,x2 in ((p,r),(c,d)):
        put(T,v,x1);put(T,x1,x2);put(T,x2,h)
    put(T,h,k,a,b)
    put(T,k,f);put(T,f,l);put(T,l,y)
    put(T,k,g,18);put(T,g,z)
    put(T,p,f,3*1024);put(T,l,g,3*8192)
    closed=copy(R)
    put(closed,w,v)
    for i in T:
        for j,price in T[i].items():
            if j>i:put(closed,i,j,*price)
    block=induced(T,{y,z})
    F=copy(block)
    root=N+10
    put(F,l,root);put(F,g,root)
    check(closed,'host')
    check(block,'block')
    # Simple 3-connected marker completion of the logical incidence shape.
    # This does not turn the weighted links into full physical poles.
    cap=copy(F)
    put(cap,v,root)
    for x in (r,c,d):
        i,j=cap[x]
        cap=induced(cap,{x})
        put(cap,i,j)
    assert all(len(row)==3 for row in cap.values())
    assert all(connected(induced(cap,set(pair))) for pair in combinations(cap,2))
    print('marker cap',len(cap),'cubic sites, connected under every two deletions')
    check(F,'fold')
    assert all(len(closed[i])==5 for i in (y,z))
    assert len(closed[v])==3 and len(closed[w])==3 and len(closed[q])==2
    assert all(len(closed[u])==3 for u in closed[q])
    assert set(T[v])=={p,c}
    assert set(closed[y])-set(R[y])=={l}
    assert set(closed[z])-set(R[z])=={g}
    assert all(len(R[i])==2 for i in (w,q))
    # Macro graph has additional low sites and subdivided strings.
    assert any(x!=q and len(row)==2 for x,row in closed.items())
    Ys=expanded_paths(T,v,y)
    Zs=expanded_paths(T,v,z)
    L=Ys|Zs
    assert expanded_paths(F,v,root)==L
    assert set(range(228,479))<=Ys
    assert set(range(244,495))<=Zs
    assert set(range(228,495))<=L
    print('through [min,max], sizes of private price differences',
          (min(L),max(L)),len(Ys-Zs),len(Zs-Ys))
    assert all({2**j-i for j in (8,) for i in (0,1,2)}<=options
               for options in (Ys,Zs))
    assert expanded_paths(R,w,y)==set(range(28,33))
    assert expanded_paths(R,w,z)==set(range(12,17))
    for label,own,other in ((y,Ys,Zs),(z,Zs,Ys)):
        P=expanded_paths(R,w,label)
        assert not any(ispower(cost+1+length) for cost in P for length in own)
        witness=next((cost,1,length,cost+1+length) for cost in sorted(P)
                     for length in sorted(other-own) if ispower(cost+1+length))
        print('forced opposite-label example',label,witness)
    # Check all placements by a single actual shortest path in R.
    hits=0
    for start in (q,w):
        price={start:0}
        todo=deque([start])
        while todo:
            u=todo.popleft()
            for x in R[u]:
                if x not in price:
                    price[x]=price[u]+1;todo.append(x)
        for x in R:
            if x==start: continue
            for j in (0,1,2):
                assert any(ispower(price[x]+j+v) for v in L)
                hits+=1
    print('all two-root all-target comparisons, shifts 0/1/2',hits)
    # The terminal passages at every direction of both folds.
    cases=0
    for (a,b),(e,f) in product(product(F[v],F[root]),product(R[q],R[w])):
        P={n for route,lo,hi in allpaths(F,v,root) if route[1]==a and route[-2]==b
           for n in range(lo,hi+1)}
        Q={lo for route,lo,hi in allpaths(R,q,w) if route[1]==e and route[-2]==f}
        for j in (0,1,2):
            assert any(ispower(x+y+j) for x in P for y in Q)
            cases+=1
    print('four prescribed incidence choices, shifts 0/1/2',cases)


if __name__=='__main__':
    example()
