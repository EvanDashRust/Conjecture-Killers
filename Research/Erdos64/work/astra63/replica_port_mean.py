"""Direct physical cross-copy prices for all small labelled two-pole branches."""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def graph(n,edges):
    result=[set() for _ in range(n)]
    for u,v in edges:
        assert u!=v and v not in result[u]
        result[u].add(v)
        result[v].add(u)
    return result


def connected(g,removed):
    keep=set(range(len(g)))-removed
    if not keep:
        return False
    front=[next(iter(keep))]
    seen=set(front)
    while front:
        u=front.pop()
        for v in g[u]&keep-seen:
            front.append(v)
            seen.add(v)
    return seen==keep


def paths(g,s,t):
    result=set()
    def visit(u,used):
        if u==t:
            result.add(len(used)-1)
            return
        for v in g[u]-used:
            visit(v,used|{v})
    visit(s,{s})
    return result


def has_short_cycle(g):
    def walk(s,u,used):
        if len(used) in (4,8) and s in g[u]:
            return True
        return len(used)<8 and any(walk(s,v,used|{v}) for v in g[u]-used if v>s)
    return any(walk(s,s,{s}) for s in range(len(g)))


def replicate(n,edges,m):
    def lift(j,u):
        return u if u<2 else u+j*(n-2)
    return graph(2+m*(n-2),[(lift(j,u),lift(j,v)) for j in range(m) for u,v in edges])


def cross_mean(n,edges,ports):
    g=replicate(n,edges,3)
    assert all(connected(g,{v}) for v in range(len(g))) and not has_short_cycle(g)
    prices=[paths(g,u,v+n-2) for u in ports for v in ports]
    return Fraction(sum(max(p)-2*min(p) for p in prices),len(prices))


def test_small():
    for n in range(3,7):
        choices=list(combinations(range(n),2))[1:]   # omit pole edge
        counts=Counter()
        for mask in range(1<<len(choices)):
            edges=[edge for j,edge in enumerate(choices) if mask>>j&1]
            g=graph(n,edges)
            ports=[u for u in range(2,n) if len(g[u])==2]
            if not ports or min(map(len,g[2:]))<2 or not g[0] or not g[1]:
                continue
            if g[0]&g[1] or not connected(g,{0,1}) or has_short_cycle(g):
                continue
            cap=graph(n,edges+[(0,1)])
            if not all(connected(cap,{v}) for v in range(n)):
                continue
            transits=paths(g,0,1)
            if any(a+b in (4,8) for a in transits for b in transits):
                continue
            mean=cross_mean(n,edges,ports)
            assert mean>=Fraction(3,2), (edges,ports,mean)
            counts[mean]+=1
        print("branch sites",n,"labelled survivors",sum(counts.values()),
              "cross-copy means",[(str(k),v) for k,v in sorted(counts.items())])


def equal_arms():
    for m in (3,4,7,11):
        edges=[(0,2),(2,3),(3,1)]
        g=replicate(4,edges,m)
        assert {len(row) for row in g[2:]}=={2} and not has_short_cycle(g)
        prices=[paths(g,u,v) for u,v in combinations(range(2,len(g)),2)]
        e=sum(max(p)-2*min(p) for p in prices)
        assert e==3*m*m
        print("three-edge arms",m,"ports",2*m,"total",e,"mean",Fraction(e,len(prices)))


if __name__=="__main__":
    test_small()
    equal_arms()
    triangle_branch=[(0,2),(2,3),(3,4),(4,5),(5,1),(3,6),(4,6)]
    result=cross_mean(7,triangle_branch,[2,5,6])
    assert result==Fraction(58,9)
    print("five-edge branch with a private triangle at its middle edge, cross-copy mean",result)
