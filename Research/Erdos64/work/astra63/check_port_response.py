"""Direct incidence replay for port_response.md."""
from collections import Counter, defaultdict
from itertools import combinations, product

assert __debug__
stats = Counter()


def subs(s):
    x=s
    while True:
        yield x
        if x==0: break
        x = (x-1) & s


def oneplus(n):
    return sum(1 << j for j in subs(n))


def check(n, edges):
    adj = [set() for _ in range(n)]
    for i,j in edges:
        adj[i].add(j)
        adj[j].add(i)
    seen = {0}
    for _ in range(n):
        seen.update(set().union(*(adj[x] for x in seen)))
    if len(seen)<n:
        return
    m=len(edges)
    sz=1<<m
    r=m-n+1
    boundary=[0]*sz
    for s in range(1,sz):
        a=s&-s
        i,j=edges[a.bit_length()-1]
        boundary[s]=boundary[s^a] ^ (1<<i) ^ (1<<j)

    # Polynomial bits in t over F_2. Direct sum over ordered disjoint
    # edge sets; no path or forest routine is used in these coefficients.
    actual=defaultdict(int)
    powers = [oneplus(i) for i in range(m+2)]
    for red in range(sz):
        for blue in subs((sz-1)^red):
            actual[boundary[red],boundary[blue]] ^= (
                powers[blue.bit_count()] << red.bit_count())
    stats["disjoint assignments"] += 3**m
    labels = [a for a in range(1<<n) if not a.bit_count()%2]
    expected = defaultdict(int)
    for M in range(sz):
        h = M.bit_count()
        if h<r or boundary[M].bit_count()!=2*h:
            continue
        vertices = boundary[M]
        F = (sz-1)^M
        possible={boundary[C] for C in subs(F)}
        if len(possible) != 1 << F.bit_count(): # not a forest
            continue
        for A,B in product(labels,repeat=2):
            if A&B&~vertices or (vertices^A^B) not in possible:
                continue
            x = (A & ~vertices).bit_count()
            y = (B & ~vertices).bit_count()
            expected[A,B] ^= powers[h+y] << (h+x)
    for A,B in product(labels,repeat=2):
        assert actual[A,B]==expected[A,B]
        assert actual[A,B].bit_length() <= n
        if actual[A,B]:
            assert (actual[A,B] & -actual[A,B]).bit_length()-1 >= r
        stats["matching comparisons"] += 1

    if min(map(len,adj))<2:
        return
    ports = [i for i in range(n) if len(adj[i])==2]
    if len(ports) not in (3,4):
        return

    def ham(u, v, used, cycle=False):
        if len(used)==n:
            return int(v in adj[u]) if cycle else int(u==v)
        return sum(ham(w,v,used|{w},cycle) for w in adj[u]-used)
    high=max(map(len,adj))>3
    norm = powers[r] << r
    if len(ports)==3:
        H=0 if high else (ham(0,0,{0},True)//2)%2
        assert actual[0,0]==H*norm
        for a,b in combinations(ports,2):
            ab=(1<<a)|(1<<b)
            assert actual[ab,0]==actual[0,ab]==H*norm
        stats["three-port graphs"] += 1
        stats["odd three-port"] += H
    else:
        H=int(actual[0,0]!=0)
        assert actual[0,0]==H*norm
        both=set()
        for a,b in combinations(ports,2):
            c,d=sorted(set(ports)-{a,b})
            ab=(1<<a)|(1<<b)
            cd=(1<<c)|(1<<d)
            h=0 if high else ham(a,b,{a})%2
            k=0 if high else ham(c,d,{c})%2
            both.add(h^k)
            Y=norm^(norm<<1)
            assert actual[ab,0]==(norm*H ^ Y*h)
            assert actual[0,ab]==(norm*H ^ (norm<<1)*h)
            assert actual[ab|cd,0]==(norm*H ^ Y*(h^k))
            assert actual[ab,cd]==(norm*H ^ Y*h ^ (norm<<1)*k)
            stats["odd path pairs"] += h
        assert len(both)==1
        stats["four-port graphs"] += 1


def decode(n,mask):
    return [(i,j) for e,(i,j) in enumerate(combinations(range(n),2))
            if (mask>>e)&1]


def main():
    for n in range(2,6):
        for mask in range(1 << (n*(n-1)//2)):
            check(n,decode(n,mask))
    for n,mask in [(7,380208),(7,439472),(8,48641120),(8,91311172)]:
        check(n,decode(n,mask))
    prism=[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]
    for x,y in combinations(prism,2):
        if set(x).isdisjoint(y):
            check(6,[e for e in prism if e!=x and e!=y])
    print(sorted(stats.items()))
    print("OK")


if __name__ == "__main__":
    main()
