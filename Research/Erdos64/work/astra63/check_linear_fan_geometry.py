"""Local controls for linear_fan_geometry.md. No template size ceiling is inferred."""

from itertools import combinations, product


def adjacency(n, edges):
    g = [set() for _ in range(n)]
    for a,b in edges:
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    return g


def component(g, start, banned=()):
    seen = set()
    todo = {start} - set(banned)
    while todo:
        x = todo.pop()
        seen.add(x)
        todo.update(g[x]-seen-set(banned))
    return seen


def paths(g, x, y, banned=frozenset(), prefix=()):
    if x == y:
        yield prefix+(x,)
        return
    for v in g[x]-banned-set(prefix):
        yield from paths(g, v, y, banned, prefix+(x,))


def arm_identity_tests():
    cases = opposite = same = 0
    for k in range(6, 24):
        for m in range(k+1):
            n = k-m
            a_rail = list(range(m+1))
            b_rail = list(range(m+1,k+2))
            for a,b in product(range(m+1),range(n+1)):
                if not 3 <= a+b <= k-3:
                    continue
                g = a+b-2
                assert g > 0 and k-4-g > 0
                assert [t for t in range(7) if t+a+b==4+g and t+k-a-b==k-g] == [2]
                cases += 1
                # Test the two ways to use a straddling ear with an interior raw.
                for left,right,i,j in [(a_rail,b_rail,a,b),(b_rail,a_rail,b,a)]:
                    for s,t in product(range(i),range(j+1,len(right))):
                        order = left[:s+1]+right[t:]+left[i:][::-1]+right[:j+1][::-1]
                        assert len(set(order))==len(order)
                        edges = {frozenset({u,v}) for u,v in zip(order,order[1:]+order[:1])}
                        assert all(frozenset(edge) in edges for edge in
                                   [(left[0],right[0]),(left[-1],right[-1]),(left[i],right[j])])
                        opposite += 1
                    for s,t in product(range(i),range(i+1,len(left))):
                        assert 2+min(i-s,t-i)>2
                        same += 1
    return cases, opposite, same


def wire_controls():
    cases = shifted = 0
    # Use only path interiors of degree two that have at least one raw incidence.
    for r in (1,2):
        for n in range(r,2*r+2):
            for bits in product([0,1],repeat=n):
                if sum(bits)!=r or any(x+y==0 for x,y in zip(bits,bits[1:])):
                    continue
                assert n-r <= r+1
                cases += 1
    for k in range(5,1000):
        for loss in [-2,-1,0,1,2]:
            h = k+loss
            assert h>=3
            if h&(h-1)==0:
                assert h>=4
                assert (h-1)&(h-2)
                shifted+=1
    return cases, shifted


def layout_prices(g, a, b):
    prices = set()
    for z,w in ((a[-1],b[-1]), (b[-1],a[-1])):
        for x in paths(g,a[0],z,{b[0],w}):
            for y in paths(g,b[0],w,set(x)):
                prices.add(len(x)+len(y)-2)
    return prices


def strip_controls():
    examined = stationary = moving = 0
    for m,n in product(range(1,4),range(4)):
        a,b = list(range(m+1)), list(range(m+1,m+n+2))
        required = list(zip(a,a[1:])) + list(zip(b,b[1:]))
        poles = {a[0],a[-1],b[0],b[-1]}
        for total in range(m+n+2, min(m+n+4,7)+1):
            optional = [e for e in combinations(range(total),2)
                        if e not in required+[(a[0],b[0]), (a[-1],b[-1])]]
            for mask in range(1 << len(optional)):
                if 2*mask.bit_count()+2*len(required) < 3*(total-len(poles))+2+2*bool(n):
                    continue
                edges = required+[e for j,e in enumerate(optional) if mask>>j&1]
                g = adjacency(total, edges)
                if any(len(g[i])<3 for i in set(range(total))-poles):
                    continue
                if any(len(g[x] & g[y])>=2 for x,y in combinations(range(total),2)):
                    continue
                examined+=1
                if not n:
                    if not g[b[0]] and len(set(map(len,paths(g,a[0],a[-1]))))==1:
                        assert m==1
                    if g[b[0]]:
                        assert any(len(p)<=7 for p in paths(g,a[0],b[0]))
                    stationary+=1
                    continue
                def separates(i,j):
                    forbidden = {a[i],b[j]}
                    left = set(a[:i]+b[:j]); right=set(a[i+1:]+b[j+1:])
                    return not any(component(g,v,forbidden) & right for v in left)
                if any(separates(i,j) for i in range(m+1) for j in range(n+1)
                       if (i,j) not in {(0,0),(m,n)}):
                    continue
                assert len(layout_prices(g,a,b))>1
                moving+=1
    return examined, stationary, moving


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("wire forms and shifted two-raw powers", *wire_controls())
    print("crossing identities, opposite and same rail tests", *arm_identity_tests())
    print("small steps, stationary steps, irreducible moving steps", *strip_controls())
