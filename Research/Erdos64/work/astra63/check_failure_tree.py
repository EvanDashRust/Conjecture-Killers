"""Local controls for fixed_root_difference and failure_tree.

The finite-state step also has a standalone kernel check in FailureTree.lean.
All graph checks in this file are on finite samples or explicit ranges.
"""
from itertools import combinations, product
from random import Random
from sys import version_info

rng=Random(640099)
banned={2,6,14}


def rooted_states():
    # Use immutable sets and recompute every cross distance directly.
    def extend(d,w,children):
        if w and any(c[1] or c[2]>=2 for c in children):
            return None
        shifts=([{0}] if d else []) + [{u+1 for u in c[0]} for c in children]
        if any(i+j in banned for a,b in combinations(shifts,2) for i in a for j in b):
            return None
        return frozenset().union(*shifts),w,sum(c[1] for c in children),1+max(
            (c[3] for c in children),default=-1)
    states={extend(1,1,[])}
    sizes=[1]
    while True:
        old=list(states)
        for s in old:
            states.update([extend(0,1,[s]),extend(1,0,[s])])
            for t in old:
                states.add(extend(0,0,[s,t]))
        states.discard(None)
        assert len(states)<100
        if len(states)==len(old):break
        sizes.append(len(states))
    assert len(states)==13 and max(v[3] for v in states)==9
    print("tree closure",sizes,"max height",max(v[3] for v in states))
    print("depth bitmask, W, W children, height")
    for d,w,z,h in sorted(states,key=lambda t:(t[3],sorted(t[0]),t[2])):
        print(sum(1<<i for i in d),w,z,h)


def connected_after(g,missing):
    start=int(not missing)
    q=[start]
    seen={start,missing}
    for x in q:
        for y in g[x]-seen:
            q.append(y)
            seen.add(y)
    return len(seen)==len(g)


def test_root(g,u):
    n=len(g)
    lengths=[set() for _ in g]
    def extend(v,seen,level):
        lengths[v].add(level)
        for w in g[v]-seen:
            extend(w,seen|{w},level+1)
    extend(u,{u},0)
    ok={x for x in range(n) if any(0<abs(a-b)<=6 for a,b in combinations(lengths[x],2))}
    if len(ok)==n-1:
        return 0
    bi={x for x in ok if len(g[x])==2}
    if any(g[x]<=bi for x in bi):
        return 1
    for base in range(n):
        starts=[]
        for x in g[base]&bi:
            for y in (g[x]&bi)-{base}:
                end=next(iter(g[y]-{x}))
                if end!=base:
                    starts.append(({x,y},end))
        for (a,w),(b,z) in combinations(starts,2):
            if not a&b and w not in b and z not in a:
                return 2
    raise AssertionError((g,u,lengths))


def check_graph(g,counts):
    if min(map(len,g))<2 or any(len(a&b)>1 for a,b in combinations(g,2)):
        return
    if not all(connected_after(g,i) for i in range(len(g))):
        return
    for u in range(len(g)):
        counts[test_root(g,u)]+=1


def small():
    counts=[0,0,0]
    for n in range(3,8):
        # Insert distinct edges by their smaller endpoint. Enforce square
        # exclusion and minimum degree as soon as a row has been fixed.
        g=[set() for _ in range(n)]
        def visit(i):
            if i==n:
                check_graph(g,counts)
                return
            for size in range(max(2-len(g[i]),0),n-i):
                for sites in combinations(range(i+1,n),size):
                    for x in sites:
                        g[x].add(i)
                        g[i].add(x)
                    if not any(len(a&b)>1 for a,b in combinations(g,2)):
                        visit(i+1)
                    for x in sites:
                        g[x].remove(i)
                        g[i].remove(x)
        visit(0)
    print("orders 3..7 rooted, all available / triple / double strand",counts)


def weighted():
    counts=[0,0,0]
    def path(g,x,y,d):
        for _ in range(d-1):
            i=len(g)
            g.append({x})
            g[x].add(i)
            x=i
        g[x].add(y)
        g[y].add(x)
    for _ in range(680):
        k=rng.choice([3,4,5])
        g=[set() for _ in range(k)]
        for x,y in combinations(range(k),2):
            path(g,x,y,rng.randint(1,7))
        check_graph(g,counts)
    for a in range(2,13):
        for b in range(a,13):
            g=[set(),set()]
            path(g,0,1,a)
            path(g,0,1,b)
            path(g,0,1,b+7)
            check_graph(g,counts)
    print("subdivision and parallel controls",counts)


def subscales():
    # Check relative exponents with rational arithmetic, in particular
    # the square-root split. Model small and extremely small xi.
    from fractions import Fraction as Q
    for j in range(1,400):
        xi=Q(1,2**j)
        gamma=min(xi/5,Q(1,200))
        assert (2+gamma)*(1-xi)<2-gamma
        assert Q(1,2+gamma)<Q(1,2)-gamma/8
        assert 2-gamma<2-min(gamma/2,Q(1,1000))<2
    print("scale checks",399)


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    rooted_states()
    small()
    weighted()
    subscales()
    print("PASS. Finite controls only.")
