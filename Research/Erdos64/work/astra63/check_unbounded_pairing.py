"""Independent controls for fixed-pairing order and flip arguments."""
from itertools import combinations, product

def edge(u,v):
    assert u!=v
    return min(u,v),max(u,v)


def four(a,b,links):
    # Rails numbered 0..a and 0..b, link list (x,y,price)
    L=sorted(links)
    (x0,y0,w0),(x1,y1,w1),(x2,y2,w2),(x3,y3,w3)=L
    assert 0<=x0<x1<=x2<x3<=a
    assert 0<=min(y1,y2)<min(y0,y3)<=max(y0,y3)<max(y1,y2)<=b
    X=(set(range(x0+1))|set(range(x3,a+1)), set(range(min(y0,y3),max(y0,y3)+1)))
    Y=(set(range(x1,x2+1)), set(range(min(y1,y2)+1))|set(range(max(y1,y2),b+1)))
    assert all(not (p&q) for p,q in zip(X,Y))
    assert 0 in X[0] and a in X[0] and 0 in Y[1] and b in Y[1]
    old=(x1-x0)+(x3-x2)+abs(y1-y2)-abs(y0-y3)
    assert old==a+b-(sum(map(len, X+Y))-6)
    return sum(t[2] for t in links)-old


def has_short_cycle(E):
    g={}
    for u,v in E:
        g.setdefault(u,set()).add(v)
        g.setdefault(v,set()).add(u)
    def dfs(u,p):
        if len(p) in (4,8) and p[0] in g[u]:
            return True
        if len(p)>=8:
            return False
        return any(dfs(v,p+[v]) for v in g[u] if v>p[0] and v not in p)
    return any(dfs(v,[v]) for v in g)


def rail_edges(a,b,c,d):
    return {edge(i,i+1) for i in range(a,b)} | {edge(i+100,i+101) for i in range(c,d)}

def test_tip_ties():
    cnt=double=ties=0
    for n,m in product(range(2,9),repeat=2):
        base=rail_edges(0,n,0,m)
        for x,y,i,j in product(range(1,n),range(1,n),range(1,m),range(1,m)):
            r=[(0,i,1),(n,j,1),(x,0,1),(y,m,1)]
            d=four(n,m,r)
            cnt+=1
            ties+=int(x==y or i==j)
            if d==0:
                double+=1
                assert has_short_cycle(base | {edge(u,v+100) for u,v,_ in r})
            assert d<=0
    print("extreme surgeries",cnt,"with ties",ties,"zero changes",double)


def rectangles():
    count=0
    for p,q in product(range(4,17),range(8,17)):
        for h,k in product((1,2),range(1,5)):
            for x in range(4,p):
                for y in (-2,0,q+1,q+5):
                    U=[(h,q,1),(x,y,k),(p,2,1)]
                    U.append((3,0,3) if y>q else (0,3,3))
                    V=[(a,b+2,c) for a,b,c in U]
                    w=four(22,25,V)
                    V[0]=(3-h,q+2,1)
                    assert abs(w-four(22,25,V))==1
                    count+=1
            for y in range(4,q):
                for x in (-4,0,p+1,p+3):
                    U=[(2,p,1),(y,x,k),(q,h,1)]
                    U.append((3,0,3) if x>p else (0,3,3))
                    V=[(a,b+4,c) for a,b,c in U]
                    w=four(22,25,V)
                    V[2]=(q,3-h+4,1)
                    assert abs(w-four(22,25,V))==1
                    count+=1
    print("rectangle exit comparisons",count)

def direct(n,m):
    # Every relation in these sizes, pruning only uncovered rows
    # and squares with two direct rungs.
    full=(1<<m)-1
    rows=[j for j in range(1,1<<m) if not (j & (j<<2))]
    total=0
    def grow(L,used):
        nonlocal total
        if len(L)<n:
            for j in rows:
                if L and ((j<<1)|(j>>1))&L[-1]:
                    continue
                if len(L)>=2 and j&L[-2]:
                    continue
                grow(L+[j],used|j)
            return
        if used!=full:
            return
        total+=1
        for a,b in combinations(range(n),2):
            if b==a+1:
                continue
            M=0
            for u in L[a+1:b]:
                M|=u
            for c,d in combinations(range(m),2):
                bits=(1<<c)|(1<<d)
                mid=(1<<d)-(1<<(c+1))
                if (M&bits)==bits and L[a]&mid and L[b]&mid:
                    return
        raise AssertionError((m,L))
    grow([],0)
    return total


def altlength(E,a,b,c,d):
    # Enumerate actual two-path linkages on the given small union.
    G={}
    for u,v in E:
        G.setdefault(u,[]).append(v)
        G.setdefault(v,[]).append(u)
    def reach(x,goal,used):
        if x==goal:
            yield used
            return
        for y in G[x]:
            if y not in used:
                yield from reach(y,goal,used|{y})
    for A in reach(a,b,{a}):
        if c+100 in A or d+100 in A:
            continue
        for U in reach(c+100,d+100,A|{c+100}):
            if len(U)-2!=b-a+d-c:
                return True
    return False

def flips():
    def options():
        for i in range(-9,10):
            yield (i,i+3)
            yield (i+3,i)
        for i in range(-9,13):
            yield (i,i)
    cnt=overlap=clear=stars=0
    for X,Y in product(options(),repeat=2):
        r=set([(1,X[0]),(2,X[1]),(Y[0],1),(Y[1],2)])
        if any(sum(a==i for a,b in r)!=1 or sum(b==i for a,b in r)!=1
               for i in [1,2]):
            continue
        a,b=min(0,*Y),max(3,*Y)
        c,d=min(0,*X),max(3,*X)
        E=rail_edges(a,b,c,d)|{edge(i,100+j) for i,j in r}
        E|={(0,200),(100,200),(3,201),(103,201),(200,201)}
        cnt+=1
        if has_short_cycle(E) or altlength(E,a,b,c,d):
            continue
        if X[0]==X[1] or Y[0]==Y[1]:
            stars+=1
            assert ((min(X)>=4 and min(Y)>=4) or (max(X)<=-1 and max(Y)<=-1))
            assert X[0]>=X[1] and Y[0]>=Y[1]
        elif min(X)>=4 and min(Y)>=4 or max(X)<=-1 and max(Y)<=-1:
            clear+=1
            assert X[0]>X[1] and Y[0]>Y[1]
        else:
            overlap+=1
            if X[0]==5:
                assert X==Y==(5,2)
                continue
            assert X==Y==(1,-2)
            for x in (-2,4):
                G=E | rail_edges(-2,4,-2,4)|{edge(x,99)}
                assert has_short_cycle(G)
    print("local flip data",cnt,"common image",stars,"overlap",overlap,"separated",clear)


if __name__=="__main__":
    test_tip_ties()
    rectangles()
    flips()
    print("covered direct systems",sum(direct(n,m) for n in range(2,8) for m in range(2,8)))
