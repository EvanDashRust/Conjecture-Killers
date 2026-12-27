"""Direct graph checks of the two-deletion compensation in separator_potential.md.

The small subdivisions may have extra bivalents. The K4-minus-edge test
cores have squares and check only the strict change of component counts.
Run with assertions on. No enumeration of possible minimum orders.
"""
from itertools import combinations, product
from collections import Counter


def node(g):
    v = len(g)
    g[v] = set()
    return v


def edge(g,a,b):
    assert a!=b and b not in g[a] and a not in g[b]
    g[a].add(b)
    g[b].add(a)


def path(g,a,b,length):
    row=[a]
    for _ in range(length-1):
        row.append(node(g))
    row.append(b)
    for x,y in zip(row,row[1:]):
        edge(g,x,y)
    return row


def slot(g,a,b,shape):
    if isinstance(shape,int):
        chain=path(g,a,b,shape)
        return set(chain[1:-1]),chain[-2]
    before=len(g)
    last=a
    for _ in range(int(shape[1])):
        left,right,w,z=[node(g) for _ in range(4)]
        edge(g,last,left)
        for x,y in combinations([left,right,w,z],2):
            if {x,y}!={left,right}:edge(g,x,y)
        last=right
    edge(g,last,b)
    return set(range(before,len(g))),last


def graph(k,shape,marker,lit=False):
    # Expand one trivalent site of K_{3,k} into the triangle v,p,b.
    # Marker is the actual route y--3 and has private interior.
    g={i:set() for i in range(k+5)}
    y,z,h = 0,1,2
    v,p,b = k+2,k+3,k+4
    for x in (y,z,h):
        for j in range(3,k+2):
            if (x,j)==(y,3):
                added,_=slot(g,x,j,marker)
            else:
                path(g,x,j,3 if lit else 1)
    path(g,h,v,3 if lit else 1)
    U={p,b}
    U.update(path(g,v,p,5 if lit else 1)[1:-1])
    U.update(path(g,v,b,5 if lit else 1)[1:-1])
    edge(g,p,b)
    I,rho=slot(g,p,z,shape)
    U.update(I)
    U.update(path(g,b,y,shape if lit else 1)[1:-1])
    return g,y,z,p,v,rho,I,U,added


def components(g,D=()):
    seen={}
    n=0
    for root in g:
        if root in seen or root in D:continue
        seen[root]=n
        todo=[root]
        while todo:
            for y in g[todo.pop()]:
                if y not in seen and y not in D:
                    seen[y]=n;todo.append(y)
        n+=1
    return seen,n


def two_connected(g):
    return all(components(g,{x})[1]==1 for x in g)


def cycle_prices(g):
    prices=set()
    for start in g:
        todo=[(start,)]
        while todo:
            route=todo.pop()
            for y in g[route[-1]]:
                if y==start and len(route)>=3:
                    prices.add(len(route))
                elif y>start and y not in route:
                    todo.append(route+(y,))
    return prices


def internal_prices(g,U,v,y):
    allowed=U|{v,y}
    prices=set()
    todo=[(v,)]
    while todo:
        route=todo.pop()
        if route[-1]==y:
            prices.add(len(route)-1);continue
        for u in g[route[-1]]:
            if u in allowed and u not in route:
                todo.append(route+(u,))
    return prices


def certificate(k,shape,marker,lit=False):
    g,y,z,p,v,rho,I,U,mark=graph(k,shape,marker,lit)
    g0={x:set(S) for x,S in g.items()}
    g0[z].remove(rho);g0[rho].remove(z)
    new={x:set(S) for x,S in g0.items()}
    edge(new,y,rho)
    assert two_connected(g) and two_connected(new)
    assert all((g[w]-I)<={p,z} for w in I) and y not in I
    assert len(g[z])==len(g[y])==k
    assert all(len(g[x]&U)==j for x,j in ((y,1),(z,1),(v,2)))
    assert all(g[x]<=U|{v,y,z} for x in U)
    gain=set();loss=set();J0=J1=0;marked=0;both=0
    for pair in combinations(g,2):
        D=frozenset(pair)
        c0,m0=components(g,D)
        c1,m1=components(new,D)
        c,n=components(g0,D)
        J0+=m0;J1+=m1
        for x in (p,z):
            if x not in D and y not in D:
                assert c0[x]==c0[y]
        pay=lambda x: int(rho not in D and x not in D and c[rho]!=c[x])
        assert m1-m0 == pay(z)-pay(y)
        if m1>m0:gain.add(D)
        if m0>m1:loss.add(D)
        if D&mark:marked+=1
        if D<=mark:both+=1
    charged=set()
    for D in loss:
        assert z in D and y not in D and rho not in D
        w,=D-{z}
        assert w in I|{p}
        c,_=components(g0,{w})
        assert all(c[rho]!=c[x] for x in set(g)-I-{w})
        witness=frozenset({y,w})
        assert witness in gain and witness not in charged
        charged.add(witness)
    assert frozenset({y,v}) in gain-charged
    assert J1>J0 and J1-J0==len(gain)-len(loss)
    if lit:
        fold={x:g[x]&(U|{v,y}) for x in U|{v,y}}
        edge(fold,rho,y)
        A=internal_prices(g,U,v,y);B=internal_prices(g,U,v,z)
        assert A==B=={shape+5,shape+6}
        for test in (g,fold,new):
            costs=cycle_prices(test)
            assert costs and all(a&(a-1) for a in costs)
        print("safe transfer",k,shape,"n",len(g),"old",J0,"new",J1,
              "equal menus",sorted(A),"loss",len(loss),"gain",len(gain))
    return Counter(systems=1,pairs=len(g)*(len(g)-1)//2,
                   losses=len(loss),gains=len(gain),marker_touch=marked,
                   marker_both=both,loss_at_p=frozenset({p,z}) in loss)


if __name__=="__main__":
    totals=Counter()
    for k,shape,marker in product((4,5,7),(1,2,3,5,8,'d1','d2','d3'),
                                   (1,2,4,6,'d1')):
        totals.update(certificate(k,shape,marker))
    print('topological checks',dict(totals))
    for k,length in product((4,5),(4,6)):
        certificate(k,length,3,True)
