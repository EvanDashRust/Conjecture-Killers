"""Two-singleton parity controls by direct path enumeration."""
from itertools import combinations
from collections import Counter

assert __debug__
stats=Counter()


def power(a):
    return a>0 and a & (a-1)==0


def h(a):
    return a==2 or (a>=3 and (power(a) or power(a+1)))


def adj(E):
    g={}
    for u,v in E:
        g.setdefault(u,set()).add(v)
        g.setdefault(v,set()).add(u)
    return g


def paths(g,a,b):
    stack=[(a,)]
    while stack:
        p=stack.pop()
        if p[-1]==b:
            yield p
        else:
            stack.extend(p+(v,) for v in g[p[-1]] if v not in p)


def cycles(E):
    # Enumerate by the last edge in this fixed list, avoiding long
    # chains of recursive stack frames.
    g={}
    out=[]
    for u,v in E:
        if u in g and v in g:
            out.extend(paths(g,u,v))
        g.setdefault(u,set())
        g.setdefault(v,set())
        g[u].add(v)
        g[v].add(u)
    return out


def parity(E):
    g=adj(E)
    roots=[v for v in g if len(g[v])==2]
    options=[set(p) for a,b in combinations(roots,2) for p in paths(g,a,b)
             if h(len(p)-1)]
    assert len(roots)<=4
    paired=sum(a.isdisjoint(b) for a,b in combinations(options,2))
    stats["pair choices"]+=paired
    return (1+len(options)+paired)%2


def edge(E,x,y):
    return (x,y) if (x,y) in E else (y,x)


def test(E,e,x):
    W=set(E)-{e}
    s,t=e
    g=adj(W)
    assert len(g[x])==3 and all(len(g[u])==3 for u in g[x])
    a=parity(W)
    for r in e:
        for p in paths(g,x,r):
            a ^= h(len(p)-2)
    for Q in paths(g,s,t):
        if x in Q:
            i=Q.index(x)
            j=len(Q)-1-i
            delta=(h(i) and h(j-1)) ^ (h(i-1) and h(j))
            a ^= delta
            stats["active two-arm terms"] += int(delta)
    pairs=[parity(W-{edge(E,x,u)}) for u in g[x]]
    assert a==sum(pairs)%2
    stats["equation checks"]+=1
    return pairs


def fixture(D):
    vertices=2*D+2
    E=[(i,(i+1)%vertices) for i in range(vertices)]
    x,t=D,vertices-1

    def path(a,b,length):
        nonlocal vertices
        new=[a]+list(range(vertices,vertices+length-1))+[b]
        vertices+=length-1
        E.extend(zip(new,new[1:]))

    l,r=vertices,vertices+1
    vertices+=2
    path(x,l,D)
    path(l,r,D+1)
    path(l,r,D+1)
    path(r,t,D-1)
    for v,N in adj(E).items():
        if len(N)==2:
            E.append((v,vertices))
            vertices+=1
    return E,(t,0),x


def main():
    for D in (4,8,16,32,64,128):
        E,e,x=fixture(D)
        g=adj(E)
        assert all(len(k) in (1,3) for k in g.values())
        C=cycles(E)
        assert sorted(map(len,C))==[2*D+2]*2+[4*D+1]*4
        t,s=e
        assert min(len(p)-1 for u in e for p in paths(g,x,u))==D
        for f in [e]+[edge(E,x,u) for u in g[x]]:
            assert parity(set(E)-{f})==1
            assert any(len(p)==4*D+1 and any(set(f)=={i,j} for i,j in
                       zip(p,p[1:]+p[:1])) for p in C)
        paired=test(E,e,x)
        assert not any(paired)
        print("D, sites, joint parities",D,len(g),paired)
        if D<=8:
            for f in E:
                if not all(len(g[i])==3 for i in f):
                    continue
                for v in g:
                    if (len(g[v])==3 and all(len(g[i])==3 for i in g[v])
                            and set(f).isdisjoint({v}|g[v])):
                        test(E,f,v)
    for m in [6,7,9,10,11,12,13]:
        E=[(v,(v+1)%m) for v in range(m)]
        # Add adjacent trivalent sites and a pair of leaves at each rim site.
        for k in range(m):
            z=m+3*k
            E.extend([(k,z),(z,z+1),(z,z+2)])
        for i in range(m):
            for j in range(m):
                if (j-i)%m not in (m-1,0,1,2):
                    test(E,E[i],j)
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
