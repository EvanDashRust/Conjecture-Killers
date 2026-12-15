"""Enumerate the common-cycle unit-chord hosts at total detour 3 or below."""
from itertools import product, combinations
from collections import Counter
from physical_forest_spectrum import solve

def triples(total, minimum):
    for a in range(minimum,total-2*minimum+1):
        for b in range(minimum,total-a-minimum+1):
            yield a,b,total-a-b

def actual(n, edges, ports):
    adj = [set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    def mask(x,y):
        found = 0
        def visit(v,seen,k):
            nonlocal found
            if v==y:
                found |= 1<<k
                return
            for w in adj[v]-seen:
                visit(w,seen|{w},k+1)
        visit(x,{x},0)
        return found
    menus=[mask(x,y) for x,y in combinations(ports,2)]
    def excess(m):
        return m.bit_length()-1-2*((m&-m).bit_length()-1)
    return sum(map(excess,menus)),menus

def main():
    c=Counter()
    seen=set()
    for e in triples(3,0):
        budgets=[max(0,e[i]+e[i-1]-1) for i in range(3)]
        for n in range(4,4+2*sum(budgets)):
            for a in triples(n,1):
                starts=(0,a[0],a[0]+a[1])
                options=[]
                for i in range(3):
                    # p is distance back along arc i-1, q ahead on i.
                    # Complement to arc i leaves along i then via i-1, gaining 1+q-p.
                    for delta in range(1-e[i-1],e[i]):
                        group=[None]
                        for p in range(1,a[i-1]):
                            q=p+delta
                            if 1<=q<a[i]:
                                group.append(tuple(sorted(((starts[i]-p)%n,(starts[i]+q)%n))))
                        options.append(group)
                plain=[(v,(v+1)%n) for v in range(n)]
                for choice in product(*options):
                    chords=tuple(sorted(edge for edge in choice if edge is not None))
                    if not chords:continue
                    if len({v for edge in chords for v in edge}) != n-3: continue
                    key=(a,chords)
                    if key in seen:continue
                    seen.add(key)
                    total,menus=actual(n,plain+list(chords),starts)
                    if total<4:
                        c["low detour candidates"]+=1
                        square=any(len(({w for edge in plain+list(chords) if u in edge for w in edge if w!=u}) & ({w for edge in plain+list(chords) if v in edge for w in edge if w!=v}))>=2 for u,v in combinations(range(n),2))
                        if not square:
                            cycles=solve(n,plain+list(chords),())
                            print("square-free",n,a,chords,total,menus,cycles)
                            assert 8 in cycles
                            c["square-free low detour"]+=1
    c["distinct eligible chord hosts"]=len(seen)
    print(dict(c))
    assert c["square-free low detour"]==1 and len(seen)==63
if __name__=="__main__":
    main()
