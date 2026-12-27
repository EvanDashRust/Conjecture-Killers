"""Checks for three_bank_margin.md. Standard Python, assertions on."""
from itertools import combinations,product,permutations
from collections import Counter


def simple(n,edges):
    g=[set() for _ in range(n)]
    for x,y in edges:
        assert x!=y
        g[x].add(y)
        g[y].add(x)
    return g


def paths(g,x,y):
    def go(z,used):
        if z==y:
            yield tuple(used)
            return
        for w in g[z]-set(used):
            yield from go(w,used+[w])
    return list(go(x,[x]))


def prices(g,x,y):
    return {len(p)-1 for p in paths(g,x,y)}


def cycles(g):
    return {len(p) for x in range(len(g)) for y in g[x] if y>x
            for p in paths(g,x,y) if len(p)>2}


def short_graphs():
    for n,mask in [(3,7),(7,380208),(7,439472)]:
        yield simple(n,[e for j,e in enumerate(combinations(range(n),2)) if mask>>j&1])
    rows=(4098,13,74,22,40,208,164,352,1664,17664,2816,13312,10241,22528,8704)
    yield [{j for j in range(15) if w>>j&1} for w in rows]


def short_test():
    small={(0,0,0,0)}
    for g in short_graphs():
        n=len(g)
        assert min(map(len,g))>=2 and max(map(len,g))<=3
        assert all(v in g[w] for v,a in enumerate(g) for w in a)
        ports=[i for i,a in enumerate(g) if len(a)==2]
        assert len(ports)==3 and not cycles(g)&{4,8,16}
        summary=[]
        for a,b in combinations(ports,2):
            t=prices(g,a,b)
            assert t==set(range(min(t),n))
            d=min(t);q=max(t)-2*d
            assert q==0 or q>=2
            summary.append((d,q))
        for s,x,y in permutations(ports):
            a=min(prices(g,s,x));b=min(prices(g,s,y))
            small.add((a,b,n-1-2*a,n-1-2*b))
        print('order',n,'distance and excess',sorted(summary))
    return small


def equal_chart():
    # The two charts omit 0-2 and 1-3, respectively. Each chart by itself
    # has fresh interior sites. Between charts allow every partial injection.
    turns=((0,2),(0,3),(1,2),(1,3))
    def chart(w,omit):
        r=4;edges=[]
        for j,(x,y) in enumerate(turns):
            if j==omit:continue
            p=[x]+list(range(r,r+w[j]-1))+[y]
            edges.extend(zip(p,p[1:]))
            r+=w[j]-1
        return r,edges
    tally=Counter()
    for a,b in product(range(1,4),repeat=2):
        w=(a,b,4-b,4-a)
        l,f=chart(w,0)
        h,k=chart(w,3)
        def match(mapping,n):
            if len(mapping)==h:
                yield mapping,n
                return
            for i in range(4,l):
                if i not in mapping:
                    yield from match(mapping+[i],n)
            yield from match(mapping+[n],n+1)
        for m,n in match(list(range(4)),l):
            tally['tried']+=1
            g=simple(n,f+[(m[x],m[y]) for x,y in k])
            if any(len(g[v])!=2 for v in range(4)) or max(map(len,g))>3:continue
            if cycles(g)&{4,8}:continue
            if any(min(len(p)-1 for p in paths(g,x,y) if min(p[1:-1],default=4)>=4)<z
                   for (x,y),z in zip(turns,w)):continue
            tally['partial']+=1
            spare=[v for v in range(4,n) if len(g[v])==2]
            assert len(spare)==2
            x,y=spare
            if x not in g[y]:
                g[x].add(y);g[y].add(x)
                assert cycles(g)&{4,8}
    print('two tight charts, overlays',tally['tried'],'partial before filling',tally['partial'])


def layers(total,allow_mark):
    # All relaxation budgets needed below are at most five.
    for r in range(total//2+1):
        for cost in product(range(2,total+1),repeat=r):
            if sum(cost)>total:continue
            for p in product(*(range(0,z+3) for z in cost)):
                if sum(int(z==2 and x==4) for z,x in zip(cost,p))>allow_mark:continue
                yield cost,p


def budgets(tiny):
    internal=split=0
    for cost,p in layers(4,1):
        k=len(cost)
        # At most k+1 bare rungs and one more seam than cells.
        assert sum(p)+2*(2*k+2)<=19
        internal+=1
    def ends(cost,p):
        k=len(cost)
        # k+1 bare rungs and one seam per cell before the marked seam.
        cap=sum(p)+2*(2*k+1)
        for r in tiny:
            if sum(r[:2])<=cap:yield r
        for u,v in product(range(9,cap+1),repeat=2):
            if u+v<=cap:
                for q0,q1 in product((2,),(2,3)):
                    if 2*u+q0>=20 and 2*v+q1>=20:
                        yield (u,v,q0,q1)
    for cost,p in layers(5,0):
        for i in range(len(cost)+1):
            for A,B in product(ends(cost[:i],p[:i]),ends(cost[i:],p[i:])):
                if A[2]+B[2]>2 or A[3]+B[3]>3:continue
                split+=1
                d0=A[0]+B[0]+1
                d1=A[1]+B[1]+2
                # d1 is a lower bound using only the two attachment edges.
                # The maximum is always at least 2*d1-2+q_A1+q_B1.
                if d0>=10:
                    assert 2*d1-2+A[3]+B[3]>2*d0+1
    print('low-charge arithmetic, internal',internal,'longitudinal',split)
    for q in range(2,20):
        d=5*q+9
        assert 20*(q-1)>=d+1
    assert 20>5


if __name__=='__main__':
    assert __debug__
    tiny=short_test()
    equal_chart()
    budgets(tiny)
    print('PASS. Local controls, no new order census.')
