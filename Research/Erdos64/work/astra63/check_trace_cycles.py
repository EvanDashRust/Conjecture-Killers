"""Integer field and labelled graph controls for trace_cycles.md.
Field elements are coefficient masks for polynomials over F2.
No third-party package or network input is needed.
"""
from itertools import combinations, product
from collections import Counter
from math import comb


def dyadic(n):
    return n > 0 and not n & (n-1)


def field(s, modulus):
    q = 1 << s
    assert modulus.bit_length() == s+1
    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a *= 2
            if a >= q:
                a ^= modulus
            b //= 2
        return r
    table = [[mul(i, j) for j in range(q)] for i in range(q)]
    assert all(len(set(r)) == q for r in table[1:])
    def power(x, k):
        a = 1
        while k:
            if k & 1:
                a = table[a][x]
            x = table[x][x]
            k //= 2
        return a
    def trace(x):
        y = 0
        for _ in range(s):
            y ^= x
            x = table[x][x]
        return y
    tr = [trace(x) for x in range(q)]
    assert set(tr) == {0, 1} and sum(tr) == q//2
    f = [1] + [table[tr[x]][power(x, q-2)] for x in range(1, q)]
    for x in range(q):
        value = 0
        for i in range(s):
            value ^= power(x, (1 << i)-1)
        assert f[x] == value
    for k in range(1, q-1):
        for bit in (0, 1):
            moment = 0
            for x in range(1, q):
                if tr[x] == bit:
                    moment ^= power(x, q-1-k)
            assert moment == int(dyadic(k))
    return table, power, tr, f


def cycles(n, edges):
    """Literal simple cycles, once by least start and direction."""
    adj = [[] for _ in range(n)]
    for i, (a,b) in enumerate(edges):
        adj[a].append((b,i))
        adj[b].append((a,i))
    for start in range(n):
        stack = [(start, start, 0, 1 << start)]
        while stack:
            v, first, path, used = stack.pop()
            for w, i in adj[v]:
                if w == start:
                    if path and first < v:
                        yield path | (1 << i), used
                elif w > start and not (used >> w) & 1:
                    stack.append((w, first if path else w,
                                  path | (1 << i), used | (1 << w)))


def polynomial(n, edges):
    pack = {0: 0}
    for c, verts in cycles(n, edges):
        if dyadic(c.bit_count()):
            for mask, occupied in list(pack.items()):
                if not verts & occupied:
                    pack[mask | c] = verts | occupied
    return set(pack)


def flow_poly(n, edges, table, f):
    """Enumerate field flows on a tree basis. Use only on tiny graphs."""
    parent = list(range(n))
    tree = [[] for _ in range(n)]
    free = []
    def rep(v):
        while parent[v] != v:
            v = parent[v]
        return v
    for e,(v,w) in enumerate(edges):
        a,b = rep(v),rep(w)
        if a == b:
            free.append((e,v,w))
        else:
            parent[a] = b
            tree[v].append((e,w))
            tree[w].append((e,v))
    post=[]
    seen=set()
    for v in range(n):
        if v in seen:
            continue
        seen.add(v)
        stack=[v]
        while stack:
            x=stack.pop()
            for e,y in tree[x]:
                if y not in seen:
                    seen.add(y)
                    post.append((e,x,y))
                    stack.append(y)
    coeff = {}
    for vals in product(range(len(f)), repeat=len(free)):
        a = [0]*len(edges)
        b = [0]*n
        for (e,x,y),v in zip(free, vals):
            a[e]=v
            b[x]^=v
            b[y]^=v
        for e,x,y in reversed(post):
            a[e]=b[y]
            b[x]^=a[e]
            b[y]^=a[e]
        assert not any(b)
        z,mask = 1,0
        for i,v in enumerate(a):
            if v:
                mask|=1 << i
                z=table[z][f[v]]
        coeff[mask]=coeff.get(mask,0)^z
    assert all(v in (0,1) for v in coeff.values())
    return {i for i,z in coeff.items() if z}


def splits(a,b):
    # Literal binomial coefficients in the two partial fractions.
    z=set()
    for x,y in ((a,b),(b,a)):
        for i in range(1,x+1):
            if dyadic(i) and comb(x+y-i-1,y-1)%2:
                z.symmetric_difference_update({x+y-i})
    return z


def theta(a,b,c,d):
    return (dyadic(a+b)*dyadic(c+d) +
            sum(dyadic(i+j) for i in splits(a,b) for j in splits(c,d)))%2


def four_path(lens):
    edges=[]
    n=2
    for k in lens:
        p=[0]+list(range(n,n+k-1))+[1]
        edges.extend(zip(p,p[1:]))
        n+=k-1
    return n,edges



def recurrence_checks(fields):
    """Compare mixed-trace elimination with direct summation on connected
    small supports and with deliberately missing regular constant terms.
    """
    from functools import lru_cache

    def distribute(ids, n):
        if len(ids) == 0:
            if n == 0:
                yield ()
            return
        for v in range(n+1):
            for other in distribute(ids[1:], n-v):
                yield (v,) + other

    @lru_cache(None)
    def rec(n, data, constant):
        e = [(a,b) for a,b,l,t in data]
        if not e:
            return 1
        opt = next(cycles(n, e), None)
        if opt is None:
            return 0
        D = opt[0]
        out = 0
        mask = D
        while mask:
            bits = {t for i,(_,_,l,t) in enumerate(data) if mask >> i & 1}
            if len(bits) == 1:
                bit = next(iter(bits))
                total = sum(l for i,(_,_,l,t) in enumerate(data) if mask >> i & 1)
                other = [i for i in range(len(e)) if (D ^ mask) >> i & 1]
                for p in range(total + 1):
                    if not dyadic(p) and not (p == 0 and bit == 0 and constant):
                        continue
                    for h in distribute(other, total-p):
                        delta = dict(zip(other,h))
                        if not all(comb(data[i][2]+t-1,t)%2 for i,t in delta.items()):
                            continue
                        new = tuple((a,b,l+delta.get(i,0),t ^ (bit if i in delta else 0))
                                    for i,(a,b,l,t) in enumerate(data) if not mask >> i & 1)
                        out ^= rec(n,new,constant)
            mask = (mask-1) & D
        return out

    def oracle(n, edges, weights, f):
        mul, power, tr, _ = f
        q = len(mul)
        assert sum(weights) < q-1
        # Assignments of chord values determine all bridges and tree edges.
        tree, extra = [], []
        comp = list(range(n))
        for i,(a,b) in enumerate(edges):
            if comp[a] == comp[b]:
                extra.append(i)
            else:
                tree.append(i)
                s,d=comp[a],comp[b]
                comp=[d if h==s else h for h in comp]
        order=[]
        while tree:
            deg=Counter(v for i in tree for v in edges[i])
            x=next(v for v,k in deg.items() if k==1)
            i=next(i for i in tree if x in edges[i])
            order.append((i,x,sum(edges[i])-x))
            tree.remove(i)
        result = Counter()
        for vals in product(range(1,q),repeat=len(extra)):
            flow=[0]*len(edges)
            debt=[0]*n
            for i,val in zip(extra,vals):
                flow[i]=val
                for v in edges[i]:
                    debt[v]^=val
            for i,x,y in order:
                flow[i]=debt[x]
                debt[y]^=debt[x]
                debt[x]=0
            assert not any(debt)
            if 0 in flow:
                continue
            z = 1
            for t,l in zip(flow,weights):
                z=mul[z][power(t,q-1-l)]
            result[tuple(tr[t] for t in flow)] ^= z
        return result

    records=0
    misses=0
    supports=[(3,[(0,1),(1,2),(0,2)]),
              (4,[(0,1),(1,2),(0,2),(1,3),(2,3)]),
              (4,list(combinations(range(4),2))),four_path((1,2,2,3))]
    for n,edges in supports:
        for j in [0,1,2,3]:
            weights=[1+(j!=0 and i%3==j-1) for i in range(len(edges))]
            actual=oracle(n,edges,weights,fields[4])
            for bits in product((0,1),repeat=len(edges)):
                if any(sum(b for e,b in zip(edges,bits) if v in e)%2 for v in range(n)):
                    assert actual[bits] == 0
                    continue
                data=tuple((a,b,l,t) for (a,b),l,t in zip(edges,weights,bits))
                ans=rec(n,data,True)
                assert actual[bits]==ans,(data,actual[bits],ans)
                misses += (rec(n,data,False)!=ans)
                records+=1
    print('mixed-trace checks', records, 'failures if regular terms omitted', misses)
    assert misses

def main():
    fields = {s: field(s,m) for s,m in
              [(2,7),(3,11),(4,19),(5,37),(6,67),(7,131)]}
    print('two reciprocal moment lists checked, field orders',
          [2**s for s in fields])
    recurrence_checks(fields)
    tab,_,_,f=fields[3]
    count=0
    available=list(combinations(range(4),2))
    for mask in range(64):
        e=[a for j,a in enumerate(available) if mask>>j&1]
        assert flow_poly(4,e,tab,f)==polynomial(4,e)
        count+=1
    print('all subgraphs of labelled K4, full coefficient checks',count)
    e=[(0,1),(0,4),(0,7),(1,2),(1,6),(2,5),(2,8),(3,4),
       (3,6),(3,7),(4,9),(5,8),(5,9),(6,9),(7,8)]
    assert all(sum(v in edge for edge in e)==3 for v in range(10))
    p=polynomial(10,e)
    hist=Counter(k.bit_count() for k in p)
    by_cycle=Counter(a.bit_count() for a,_ in cycles(10,e) if dyadic(a.bit_count()))
    assert by_cycle=={4:2,8:10} and hist=={0:1,4:2,8:10}
    print('cubic countercontrol',sorted(hist.items()),'all-ones parity',len(p)%2)
    tab,pow_,tr,f=fields[4]
    tested=0
    for lens in product(range(1,5),repeat=4):
        if sum(lens)>=15 or lens.count(1)>1:
            continue
        P=[i for i,t in enumerate(tr) if t]
        z=0
        for a,b,c in product(P,repeat=3):
            d=a^b^c
            t=1
            for value,length in zip((a,b,c,d),lens):
                t=tab[t][pow_(value,15-length)]
            z^=t
        assert z==theta(*lens), (lens,z)
        tested+=1
    print('four-path contractions compared with direct sums',tested)
    lens=(1,2,4,5)
    n,e=four_path(lens)
    assert polynomial(n,e)=={0}
    assert flow_poly(n,e,tab,f)=={0, (1<<len(e))-1}
    assert theta(*lens)==1
    print('four-path exception',lens,'physical cycle lengths',
          sorted(a.bit_count() for a,_ in cycles(n,e)))
    print('PASS. These checks do not prove nonvanishing on arbitrary graphs.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
