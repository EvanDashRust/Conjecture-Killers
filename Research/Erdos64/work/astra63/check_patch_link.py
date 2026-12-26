"""Finite geometry checks for patch_on_link and one_exit_frontier.

No large-price hypothesis or asymptotic threshold is inferred here.
"""
from itertools import combinations
from random import Random
from sys import version_info

rng=Random(641711)


def paths(g,x,y,allowed):
    def visit(route):
        if route[-1]==y:
            yield route
        else:
            for v in (g[route[-1]]&allowed)-set(route):
                yield from visit(route+[v])
    yield from visit([x])


def core(g,t,sites):
    out=t&sites
    for x,y in combinations(t&sites,2):
        for p in paths(g,x,y,sites):
            out.update(p)
    return out


def component(g,x,sites):
    q=[x]
    seen={x}
    for v in q:
        for w in (g[v]&sites)-seen:
            q.append(w)
            seen.add(w)
    return seen


def boundary(g,s):
    return set().union(*(g[x] for x in s))-s


def graph(n,e):
    g=[set() for i in range(n)]
    for x,y in e:
        g[x].add(y)
        g[y].add(x)
    return g


def transversal():
    cuts=sites=desc=0
    for n in range(4,7):
        e=list(combinations(range(n),2))
        whole=set(range(n))
        t={0,1,2}
        for bits in range(1<<len(e)):
            if bits.bit_count()<n-1:continue
            g=graph(n,[p for i,p in enumerate(e) if bits>>i&1])
            D=core(g,t,whole)
            if len(D)<4:continue
            for u,x in ((0,3),(1,3)):
                if x not in D:continue
                for Q in [{1},{2},{4}&whole,{0,2},{4,5}&whole]:
                    if u in Q or not Q:continue
                    after=core(g,t,D-Q)
                    if x in after or u not in after:continue
                    if x not in component(g,u,D-Q):continue
                    cuts+=1
                    for r in paths(g,u,x,(D-Q)-(t-{u})):
                        idx=max(i for i,v in enumerate(r) if v in after)
                        assert set(r[:idx+1])<=after
                        V=component(g,x,D-Q-after)
                        assert boundary(g,V)&after=={r[idx]}
                        sites+=1
                        # All joints cutting off x on this suffix must
                        # expose an actual Q site, not just a formal end.
                        for v in r[idx:-1]:
                            branch=component(g,x,D-Q-{v})
                            if branch&t:continue
                            assert boundary(g,branch)&Q
                            desc+=1
    print("transversal tests, private prefixes, exposed sides",cuts,sites,desc)


def prefixes():
    checks=prices=0
    for _ in range(9000):
        # A traversal from 0 to n, with an auxiliary rail entering it
        # at one internal site x. The rail can reverse order many times.
        n=rng.randrange(3,11)
        v=list(range(1,n))
        rng.shuffle(v)
        rail=[0]+v[:rng.randrange(1,n)]
        e=list(zip(range(n),range(1,n+1)))+list(zip(rail,rail[1:]))
        g=graph(n+1,e)
        A=set(range(n+1))
        assert core(g,{0,n},A)==A
        x=rail[-1]
        assert component(g,x,A-{0,n})==A-{0,n}
        checks+=1
        # A triangle on two rail sites is an all-pairs menu of
        # diameter one. Test an explicitly usable changed path.
        if len(rail)<3:continue
        y,z=rail[-2:]
        a=n+1
        g=graph(n+2,e+[(y,a),(z,a)])
        attainable=set()
        for p in paths(g,0,n,A|{a}):
            if a in p:
                assert y in p and z in p
                attainable.add(len(p)-1)
        assert attainable
        base={len(p)-1 for p in paths(g,0,n,A)}
        assert all(price-1 in base for price in attainable)
        prices+=len(attainable)
    print("re-entering rail unions and triangle prices",checks,prices)


def pairings():
    checks=0
    for n in range(1,60):
        for _ in range(1000):
            hits=[rng.randrange(n+4) for j in range(n)]
            on_tip=[rng.randrange(4)==0 for i in range(n+4)]
            left=0
            for h in set(hits):
                k=hits.count(h)
                if k==1:left+=1
                else:left+=int(on_tip[h])+(k-int(on_tip[h]))//2
            assert left*3>=n
            checks+=1
    print("blue rail pairing controls",checks)


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    prefixes()
    pairings()
    transversal()
    print("PASS. Finite controls only.")
