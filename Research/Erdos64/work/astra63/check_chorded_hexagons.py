"""Local certificate for hexagon factors, including internal matching edges.
Use Python 3.10+ without -O and place check_hexagon_parallel.py alongside it.
The accompanying note proves the reductions to these finite tests.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from typing import NamedTuple

import check_hexagon_parallel as old

assert __debug__
H, R = "H", "R"
P = (1, 4, 3, 5)
M = {"1": (2, 6), "2": (3, 5), "3": (4,),
     "r": (3, 4, 5, 6), "a": (2, 5, 6), "s": (4, 5), "w": (3, 4, 5)}
K, A, EXP = 59, 12, 15
POWERS = tuple(1 << i for i in range(2, EXP+1))


def q(i, j=0):
    return str(min((i-j) % 6, (j-i) % 6))


def T(i, j):
    assert i in P and j in P and i != j
    if 1 in (i, j):
        return "s" if 4 in (i, j) else "r"
    return "a" if 4 in (i, j) else "w"


def turn(site, i, j):
    return q(i, j) if site == H else T(i, j)


def physical_menus():
    # All simple paths within the six-site pieces, plus one seam.
    rim = {tuple(sorted((i, (i+1) % 6))) for i in range(6)}
    chords = [e for e in combinations(range(6), 2) if e not in rim]
    def square(edges):
        for i, j in combinations(range(6), 2):
            def nbr(v):
                return {a+b-v for a,b in edges if v in (a,b)}
            if len(nbr(i) & nbr(j)) >= 2:
                return True
        return False
    assert all(square(rim | {x}) == (q(*x) == "3") for x in chords)
    assert all(square(rim | {x,y}) for x,y in combinations(chords,2)
               if not set(x) & set(y))
    for site in (H,R):
        edges = rim if site == H else rim | {(0,2)}
        for u,v in combinations(range(6) if site == H else P, 2):
            options = set()
            def visit(p):
                if p[-1] == v:
                    options.add(len(p))
                    return
                for a,b in edges:
                    if p[-1] in (a,b):
                        w = a+b-p[-1]
                        if w not in p:
                            visit(p+(w,))
            visit((u,))
            assert tuple(sorted(options)) == M[turn(site,u,v)]
    print("Chord exclusions and 21 physical menus checked")


def sortword(s):
    return "".join(sorted(s))


@cache
def words(w):
    return sum(M[t][0] for t in w), sum(M[t][-1] for t in w)


@cache
def mask(k,z,a,w):
    # Exact sumset with no unmarked r.
    it = 1
    for c in "1"*(k-z)+"2"*z+"a"*a+w:
        new = 0
        for j in M[c]:
            new |= it << j
        it = new
    return it


@cache
def bounds(k,z,a,w):
    x,y = words(w)
    return 2*k+z+2*a+x, 6*k-z+6*a+y


def in_range(lo,hi):
    return 1 << (max(4,lo)-1).bit_length() <= hi


@cache
def hit(k,z,a,r,w):
    assert 0 <= z <= k and a >= 0 and r >= 0
    if r or "r" in w:
        lo,hi = bounds(k,z,a,w)
        return in_range(lo+3*r,hi+6*r)
    it = mask(k,z,a,w)
    return any(it >> (1 << b) & 1 for b in range(2,it.bit_length().bit_length()))


def counts(k,p):
    # p = 0 at a pair boundary. Otherwise p is the latest unpaired H turn.
    if not k:
        return (0,)
    n = k - bool(p)
    return tuple(sorted({n//2 + (p==2), (n+1)//2 + (p==2)}))


class Row(NamedTuple):
    k: int       # intervening H turns
    z: int       # twos among them
    a: int       # intervening a turns
    r: int       # intervening r turns
    site: str
    u: int       # socket facing the younger path
    t: int       # socket facing the older path
    f: int       # landing
    w: str       # through turn
    j: str       # turn from the landing toward the younger path

    @property
    def age(self):
        return self.k+self.a+self.r+1

    @property
    def pure(self):
        return self.site == H and not self.a+self.r


def tips():
    for t in (1,2):
        for f in range(1,6):
            yield H,0,t,f,str(t),q(f)
    # Up to exchanging side sockets 3,5.
    for u in (1,4,3):
        for t,f in product(P,repeat=2):
            if u not in (t,f) and T(u,t) in "ra":
                yield R,u,t,f,T(u,t),T(u,f)


@cache
def failures(k,z,a,w):
    # For r>0 all the costs form an interval. If D is the preceding power,
    # L=D+b with b>=1 and 2D>U, hence 2b < 2L-U.
    out = []
    if not hit(k,z,a,0,w):
        out.append(0)
    lo,hi = bounds(k,z,a,w)
    assert lo <= 256
    for b in range(1,(2*lo-hi+1)//2):
        for d in POWERS:
            t = d+b-lo
            if t>0 and not t%3 and not hit(k,z,a,t//3,w):
                out.append(t//3)
    return tuple(sorted(set(out)))


@cache
def rows(p,extra):
    assert p in (0,1,2) and len(extra) <= 2
    out = []
    for site,u,t,f,w,j in tips():
        for k in range(K+1):
            if t == f and (site == R or k%2 != bool(p)):
                continue
            for z in counts(k,p):
                if site == H and z+(w=="2") not in counts(k+1,p):
                    continue
                for a in range(A+1):
                    for r in failures(k,z,a,sortword(extra+j)):
                        out.append(Row(k,z,a,r,site,u,t,f,w,j))
    return tuple(out)


def single(x,s):
    return hit(*x[:4],sortword(s+x.j))


def segment(x,y):
    # None if impossible. For distinct ages count only the unmarked interior.
    if x.age > y.age:
        x,y = y,x
    if x.age == y.age:
        if x[:7] != y[:7] or x.f == y.f:
            return None
        return 0,0,0,0,turn(x.site,x.f,y.f)
    if x.t == x.f:
        return None
    k = y.k-x.k-(x.site==H)
    z = y.z-x.z-(x.w=="2")
    a = y.a-x.a-(x.w=="a")
    r = y.r-x.r-(x.w=="r")
    if min(z,k-z,a,r) < 0:
        return None
    return k,z,a,r,turn(x.site,x.f,x.t)+y.j


def joint(x,y,s):
    v = segment(x,y)
    return v is not None and not hit(*v[:4],sortword(v[4]+s))


def prev(x,site):
    # Necessary for a landing record if the immediate predecessor has this type.
    return (x.site == site if x.age == 1 else
            x.k > 0 if site == H else x.a+x.r > 0)


def hrow(i,f,t,z=None):
    if z is None:
        z = (i-1)//2 + (i%2==0 and t==1)
    return Row(i-1,z,0,0,H,0,t,f,str(t),q(f))


def context(row,x):
    return all(segment(y,x) is not None for y in row)


# Physical checks. A link has a bit mask of prices if it contains no r.
# With at least one r the full integer interval is available.
def link_cost(k,z,a,r):
    assert min(z,k-z,a,r) >= 0
    low,high = bounds(k,z,a,"")
    return low+3*r+1,high+6*r+1,0 if r else mask(k,z,a,"") << 1


EDGE = (1,1,2)


def plus(x,y):
    l,h,m = x
    p,q,n = y
    if m and n:
        if m.bit_count() < n.bit_count():
            m,n = n,m
        value = 0
        while n:
            b = n & -n
            value |= m << (b.bit_length()-1)
            n ^= b
    else:
        value = 0
    return l+p,h+q,value


def wins(p):
    l,h,m = p
    if not m:
        return in_range(l,h)
    return any(m >> (1<<b) & 1 for b in range(2,h.bit_length()))


ROOT = Row(0,0,0,0,H,0,0,0,"","")


def physical(marks,edges,extras):
    # marks[0] is the H root. All other marks use age as key.
    sites = extras | {i:x.site for i,x in marks.items()}
    base = {v:6*i for i,v in enumerate(sites)}
    g = [[] for _ in range(6*len(sites))]
    special = []
    def add(u,v,w=EDGE):
        assert u != v and all(j!=v for j,_ in g[u])
        g[u].append((v,w))
        g[v].append((u,w))
    for site,x in base.items():
        for j in range(6):
            add(x+j,x+(j+1)%6)
        if sites[site] == R:
            add(x,x+2)
    for (i,u),(j,v) in edges:
        assert i != j
        add(base[i]+u,base[j]+v)
        special.append((base[i]+u,base[j]+v,EDGE))
    path = sorted(marks)
    for i,j in zip(path,path[1:]):
        a,b = marks[i],marks[j]
        cost = link_cost(b.k-a.k-(i>0 and a.site==H), b.z-a.z-(a.w=="2"),
                         b.a-a.a-(a.w=="a"), b.r-a.r-(a.w=="r"))
        add(base[i]+a.t,base[j]+b.u,cost)
        special.append((base[i]+a.t,base[j]+b.u,cost))
    assert max(map(len,g)) <= 3

    def extend(prev,u,seen,price):
        for v,w in g[u]:
            if v == prev:
                continue
            if v == start:
                if wins(plus(price,w)):
                    return True
            elif not seen>>v & 1 and extend(u,v,seen | (1<<v),plus(price,w)):
                return True
        return False
    for start,v,w in special:
        if extend(start,v,(1<<start)|(1<<v),w):
            return True
    return False


# An R terminal. Values are the socket of arrival and the two normal exits.
R_ENDS = ((1,3,5),(4,3,5),(3,1,4))


@cache
def closed(p,u):
    _,x,y = next(rule for rule in R_ENDS if rule[0] == u)
    d,e = T(u,x),T(u,y)
    # Keep both orderings even for two exits of the same type.
    return tuple((a,b) for a,b in product(rows(p,d),rows(p,e))
                 if joint(a,b,T(x,y)))


def changes(x,a,r):
    assert x.a+a >= 0 and x.r+r >= 0
    return x._replace(a=x.a+a,r=x.r+r)


def double(x,y):
    return (x[:7] == y[:7] and (x.k,x.z,x.a,x.site,x.t)==(2,2,0,H,1)
            and x.r >= 7 and {x.j,y.j} == {"2","3"})


def r_terminals():
    counts0 = Counter()
    for p in range(3):
        for u,_,_ in R_ENDS:
            for x,y in closed(p,u):
                if not (prev(x,R) and prev(y,R)):
                    continue
                if min(x.age,y.age) > 1:
                    assert p == 2 and u in (1,3) and double(x,y)
                    assert u == 1 or x.j == "2"
                    counts0["double"] += 1
                    continue
                # The immediate exit at F uses a with its arrival.
                near,far = sorted((x,y),key=lambda t:t.age)
                assert u in (3,4) and near.j == "s" and far.age > 1
                assert u == 4 or near == y
                if u == 4:
                    assert near.w == "r"
                counts0["near"] += 1
        # A parallel s at the predecessor U exchanges the arrivals 4 and 3 at F.
        # On the arrival-4 route F returns to U via 3, with 5 the other exit.
        # On the arrival-3 route it returns to U via 4, with 1 the other exit.
        for near,far in closed(p,4):
            if near.age != 1 or near.j != "s":
                continue
            for other,swapped in closed(p,3):
                if (swapped.age==1 and swapped.u==near.f and
                    swapped.f==near.u and swapped.t==near.t):
                    assert swapped.w == "a" and near.w == "r"
                    if not other.a:
                        continue
                    # Express both older returns with predecessor U using r.
                    adjusted = changes(other,-1,1)
                    assert not joint(far,adjusted,T(5,1))
                    counts0["swapped"] += 1
    # When a boundary-complete path reaches F from a plain H, one of
    # the two exits must be very near. A non-immediate near exit uses a.
    for u,_,_ in R_ENDS:
        for x,y in closed(0,u):
            if not prev(x,H) or not prev(y,H):
                continue
            near,far = sorted((x,y),key=lambda t:t.age)
            assert u != 1 and (u==4 or near==y)
            assert far.k <= 5 and far.age > near.age
            if near.age == 1:
                assert near.site == H and near.j == "3"
                assert near.w == "2" or u == 3
                if far.age == 2:
                    assert far.site == H and far.j == "3" and near.w == "2"
            else:
                assert u == 3 and near.age == 2 and near.k == 1
                assert near.z == 0 and near.site == H and near.j == "1"
            if not far.r+far.a:
                assert near.age == 1 and near.w == "2"
                assert far.age == 2 and far.site == H and far.j == "3"
            counts0["plain"] += 1
    print("R terminals with blocking exits",sorted(counts0.items()))


def before_double():
    # Arrival at the penultimate fresh R site U, immediately before F.
    # The two exits from F go to the same old H at sockets f and 3.
    # Express both with counts before U. Compare a direct alternative from U.
    checks = Counter()
    for (site,x,y),u in product((R_ENDS[0],R_ENDS[2]),(1,3)):
        for a,b in closed(2,site):
            if not double(a,b) or a.j != "2":
                continue
            a,b = changes(a,0,-1),changes(b,0,-1)
            d,branch = ("r","w") if u == 1 else ("a","s")
            for other in rows(2,d):
                if not (joint(a,other,branch+T(site,x)) and
                        joint(b,other,branch+T(site,y))):
                    continue
                assert other.age == 1 and d == "a" and other.j in ("3","s")
                checks[other.j] += 1
    # When the immediate return goes back to H by the other ordinary socket,
    # the arrival through that socket would be a pending-1 terminal with
    # an immediate return on arrival 4. This is impossible.
    assert all(min(x.age,y.age)>1 for x,y in closed(1,4))
    print("Allowed alternatives immediately before a double",sorted(checks.items()))


# Next H site W, pending p. Each of its prescribed exits either goes directly
# to the older path or reaches one fresh, blocked R as in r_terminals().
# Codes:
#   0 direct, 1 and 2 blocked R returning immediately to W,
#   3 blocked R returning to the H just before W.
BRANCH = {1:(4,3,5),2:(3,4,1),3:(3,None,1)}


def w_routes(socket,code):
    if not code:
        return ((socket,""),)
    u,x,y = BRANCH[code]
    route = ((socket,T(u,y)),)
    return route if x is None else route+(((socket+3)%6,T(x,y)),)


def w_rows(p,prior):
    # An H at positive age one is v when prior=H.
    d = 3-p
    for code in range(4):
        if code == 3 and (prior != H or p != 2):
            continue
        routes = w_routes(d,code)
        for a in rows(p,q(d)+routes[0][1]):
            assert not code or a.k <= 5
            if not prev(a,prior):
                continue
            if code and (a.age == 1 or (prior==H and a.age == 2)):
                # W-age 1 is F-age 2. With prior=H this would reach v
                # by a normal turn using an ordinary socket. With prior=R
                # it misses the required H. W-age 2 after H is F-age 3
                # with no intervening R, forcing F-age 2 instead.
                continue
            if any(single(a,q(i)+s) for i,s in routes[1:]):
                continue
            yield a,code


def w_pairs(p,prior):
    for (a,e),(b,f) in combinations(w_rows(p,prior),2):
        if prior == H and not (e or f):
            continue
        if not all(joint(a,b,q(i,j)+x+y)
                   for i,x in w_routes(3-p,e)
                   for j,y in w_routes(p-3,f)):
            continue
        yield tuple(sorted(((a,e),(b,f)),key=lambda v:v[0].age))


def after_r():
    # Both exits tested when W was reached through a nonempty R chain.
    # In w_pairs the two arms are unordered because reflection of W
    # interchanges the prescribed exits.
    c = Counter()
    L = []
    for p in (1,2):
        for (a,e),(b,f) in w_pairs(p,R):
            assert p == 2 and not e and a.age == 1 and a.w == "r"
            assert a.j in "sw" and b.age > 1 and b.r > 0 and f in (0,2)
            c[a.j,f] += 1
            if a.j == "w" and not f:
                L.append(b)
    # With the two parallel w sockets at the predecessor, switch which one
    # enters W. If both residual exits are direct they are opposite on W.
    assert not any(joint(x,y,"3") for x,y in combinations(set(L),2))
    print("W reached through R, before the final switch",sorted(c.items()))


def after_h():
    # W reached directly from v, and some prescribed exit reaches a fresh R.
    c = Counter()
    for p in (1,2):
        for (a,e),(b,f) in w_pairs(p,H):
            assert a.age == 1 and a.site == H and not e and f in (2,3)
            assert a.t == p and (p-a.f)%6 in old.ORDINARY
            c[p,f,(p-a.f)%6] += 1
            if f == 3:
                # F sends a near branch to v. An ordinary socket is excluded
                # by after_r, so use the opposite one. W: +1 to F, -1 to z.
                assert p == 2
                edges = [((0,2),(-1,0)),((0,(p-a.f)%6),(-1,5)),
                         ((-1,1),(-2,3)),((0,3),(-2,4))]
                assert physical({0:ROOT},edges,{-1:H,-2:R})
    # Code 2. W's +d and +d+3 go to F, its -d goes to v.
    # Test the resulting extra ordinary arrivals at W by propagation.
    from itertools import permutations
    for n in range(2,5):
        for v in combinations(old.ORDINARY,n):
            for u in permutations(range(6),n):
                if any(q(v[i],v[j])==q(u[i],u[j])
                       for i,j in combinations(range(n),2)):
                    continue
                for active in range(6):
                    opposite = (active+3)%6
                    if {active,opposite} & set(u):
                        continue
                    if not any(q(v[i])+q(u[i],active) in ("12","21")
                               for i in range(n)):
                        continue
                    # An arrival requiring the opposite would reach F at
                    # socket 4 by a parallel pair with W. This can only be
                    # code 1, absent from the pair table. An arrival requiring
                    # the active socket must have its other exit also to v.
                    if any(q(v[i])+q(u[i],opposite) in ("12","21")
                           or (q(v[i])+q(u[i],active) in ("12","21")
                               and (2*u[i]-active)%6 not in u) for i in range(n)):
                        continue
                    raise AssertionError((v,u,active))
    print("W reached directly, with an R exit before propagation",sorted(c.items()))


def multiple_r():
    from itertools import permutations
    count = 0
    for n in range(2,5):
        for v in combinations(old.ORDINARY,n):
            for u in permutations(P,n):
                if any(hit(0,0,0,0,q(v[i],v[j])+T(u[i],u[j]))
                       for i,j in combinations(range(n),2)):
                    continue
                out = tuple(y for y in P if y not in u and
                            any(T(x,y) in "ar" for x in u))
                domains = []
                for y in out:
                    routes = [q(o)+T(x,y) for o,x in zip(v,u)]
                    domains.append([a for a in rows(0,routes[0])
                                    if not any(single(a,s) for s in routes)])
                count += 1
                for ans in product(*domains):
                    assert not all(joint(ans[i],ans[j],T(out[i],out[j]))
                                   for i,j in combinations(range(len(ans)),2))
    print("Multiple ordinary contacts to one R, shapes after parallels",count)


# The four ordinary exits of v. Only mixed rows are new.
def shapes():
    for shape in old.patterns():
        choices = []
        for v,u,f in shape:
            r = [] if u else [(v,(R,t),(x,y)) for t,x,y in R_ENDS]
            choices.append([(v,u,f)]+r)
        yield from product(*choices)


def arms(shape):
    for i,(v,u,f) in enumerate(shape):
        for y in f:
            if not u:
                yield i,H,y,((y,""),)
            elif u[0] == R:
                yield i,R,y,((v[0],T(u[1],y)),)
            else:
                yield i,H,y,tuple((x,q(j,y)) for x,j in zip(v,u))


def words_between(a,b):
    i,s,x,r = a
    j,_,y,t = b
    if i == j:
        return (turn(s,x,y),)
    return tuple(sorted({sortword(q(h,l)+m+n) for h,m in r for l,n in t}))


def prepare():
    global TABLE,MIXED
    # Every H arm has a 12 or 21 trigger regardless of other routes.
    pool = set().union(*(rows(0,d) for d in ("1","2","12","1a","1r","2a","2r")))
    TABLE = sorted(pool,key=lambda x:(x.pure,x.age,x))
    MIXED = sum(1<<i for i,x in enumerate(TABLE) if not x.pure)
    for d in ("1","2","12","1a","1r","2a","2r"):
        assert all(x.k<=5 for x in rows(0,d) if not x.pure or len(d)>1 and d[1] in "ra")
    print("Fan row pool",len(TABLE),"including",MIXED.bit_count(),"with an old R")


@cache
def allowed(routes):
    return sum(1<<i for i,x in enumerate(TABLE)
               if all(not single(x,q(o)+tail) for o,tail in routes))


@cache
def relation(i,words):
    x = TABLE[i]
    return sum(1<<j for j,y in enumerate(TABLE)
               if all(joint(x,y,s) for s in words))


def placements(shape):
    moves = tuple(arms(shape))
    n = len(moves)
    words = {(i,j):words_between(moves[i],moves[j])
             for i in range(n) for j in range(n) if i!=j}
    candidate = [None]*n
    def search(domains,need):
        if not domains:
            if not need:
                yield tuple(candidate)
            return
        if need and not any(m&MIXED for m in domains.values()):
            return
        _,i = min(((m&MIXED).bit_count() if need and m&MIXED
                   else len(TABLE)+m.bit_count(),i) for i,m in domains.items())
        options = domains[i]
        if need and not any(m&MIXED for j,m in domains.items() if i!=j):
            options &= MIXED
        while options:
            e = options & -options
            options ^= e
            idx = e.bit_length()-1
            child = {}
            for j,m in domains.items():
                if i == j:
                    continue
                new = m & relation(idx,words[i,j])
                if not new:
                    break
                child[j] = new
            else:
                candidate[i] = TABLE[idx]
                yield from search(child,need and not e&MIXED)
    domain = {i:allowed(arm[3]) for i,arm in enumerate(moves)}
    if all(domain.values()):
        yield from search(domain,all(s==H for _,s,_,_ in moves))


def draw(shape,row):
    ext,marks,extras = [],{0:ROOT},{}
    it = iter(row)
    for i,(v,u,f) in enumerate(shape):
        label = -i-1
        if u:
            s = R if u[0]==R else H
            extras[label] = s
            for x,t in zip(v,u[1:] if s==R else u):
                ext.append(((0,x),(label,t)))
        for y in f:
            a = next(it)
            marks[a.age] = a
            ext.append(((label if u else 0,y),(a.age,a.f)))
    assert next(it,None) is None
    return marks,ext,extras


def direct(s=old.ORDINARY):
    return tuple(old.direct(o) for o in s)


def a_head():
    return hrow(1,4,1),hrow(1,3,1),hrow(2,5,2)


def is_a(row):
    return (row[0],row[2],row[3]) == a_head()


def mixed_fan():
    prepare()
    tested,survivors = Counter(),set()
    for shape in shapes():
        kind = ("R" if any(u and u[0]==R for _,u,_ in shape)
                else "W" if any(u for _,u,_ in shape) else "direct")
        tested[kind] += 0
        for row in placements(shape):
            tested[kind] += 1
            if not physical(*draw(shape,row)):
                assert kind == "direct"
                if not is_a(row):
                    row = row[::-1]
                assert is_a(row) and not row[1].pure and row[1].k <= 5
                survivors.add(row)
    print("Mixed four-exit checks",sorted(tested.items()),
          "A variants up to reflection",len(survivors))
    relation.cache_clear()
    allowed.cache_clear()


def pure_rows():
    # Import the published loopless test. Its other assertions are checked
    # by running that certificate separately.
    shape = direct()
    out = []
    for row in old.placements(shape):
        if not old.dyadic(old.expand(*old.edges(shape,row))):
            out.append(tuple(hrow(*x) for x in row))
    assert len(out) == 888
    return out


def extra(marks,edges,extras,i,o,x):
    return physical(marks | {x.age:x},edges+[((i,o),(x.age,x.f))],extras)


def fifth():
    # A pure ordinary row, followed by a mixed opposite landing.
    options = [x for x in rows(0,"3") if not x.pure]
    assert max(x.k for x in options) == 13
    pure = pure_rows()
    n = 0
    for row in pure:
        m = max(a.age for a in row)
        if m > 13:
            continue
        for b in options:
            if b.k<m or not all(joint(a,b,q(o,3)) for a,o in zip(row,old.ORDINARY)):
                continue
            assert extra(*draw(direct(),row),0,3,b)
            n += 1
    # For an A head ignore the fourth ordinary seam altogether.
    head = a_head()
    base = draw(direct((1,4,5)),head)
    m = 0
    for b in rows(0,"3"):
        if context(head,b):
            assert extra(*base,0,3,b), b
            m += 1
    print("Mixed fifth after pure row",n,"A-head fifth tests",m)


def renumber(x,t):
    # In the path into F, the younger socket at age one is the alternative
    # 2*t in the old numbering. The older socket t is unchanged.
    if x.age == 1 and x.site == H:
        assert x.f == 3
        return hrow(1,(2*t-x.f)%6,x.t)
    return x


def penultimate():
    b1 = (hrow(3,3,1),hrow(2,4,1),hrow(1,5,2),hrow(4,3,2))
    hits = Counter()
    for t,shape,row in [(1,direct((1,4,5)),a_head()),(2,direct(),b1)]:
        marks,edges,extras = draw(shape,row)
        assert physical(marks,edges+[((1,2*t),(0,3))],extras)
        # The turn at age one is unaltered in distance. Count it among the
        # k interior turns of this alternative single circuit.
        for b in rows(0,""):
            if b.age>1 and context(row,b):
                assert extra(marks,edges,extras,1,2*t,b)
                hits[t,"direct"] += 1
        # A fresh R via the alternative socket.
        for u,x,y in R_ENDS:
            for a,b in closed(0,u):
                a,b = (renumber(x0,t) for x0 in (a,b))
                if not (context(row,a) and context(row,b)):
                    continue
                m = marks | {a.age:a,b.age:b}
                e = edges + [((1,2*t),(-1,u)),((-1,x),(a.age,a.f)),((-1,y),(b.age,b.f))]
                assert physical(m,e,{-1:R}), (t,a,b)
                hits[t,"R"] += 1
    # A mixed direct alternative, or either landing after a fresh R, has
    # k<=5. When the first eight old sites are H, the only R case remaining
    # is a near double contact to ages one and two.
    assert all(x.k<=5 for x in rows(0,"") if not x.pure)
    for g in range(2,60,4):
        for d in "ar":
            assert hit(g,g//2,0,0,"2221"+d)
    print("Alternative physical checks on A and B(1)",sorted(hits.items()))


def price_controls():
    # Literal sums test the interval shortcut and the generation of missed
    # r counts on small ranks. No cutoff proof relies on this diagnostic.
    from itertools import combinations_with_replacement
    total = 0
    tails = ["".join(w) for t in range(3)
             for w in combinations_with_replacement(sorted(M),t)]
    for k in range(7):
        for z in range(k+1):
            for a in range(4):
                for w in tails:
                    charges = {0}
                    for d in "1"*(k-z)+"2"*z+"a"*a+w:
                        charges = {b+v for b in charges for v in M[d]}
                    bad = failures(k,z,a,w)
                    for r in range(13):
                        result = any(b>=4 and b&(b-1)==0 for b in charges)
                        assert hit(k,z,a,r,w) == result == (r not in bad)
                        if r:
                            assert len(charges) == max(charges)-min(charges)+1
                        charges = {b+v for b in charges for v in M["r"]}
                        total += 1
    print("Literal sum controls",total)


def run():
    physical_menus()
    price_controls()
    assert all(hit(0,0,0,0,"2"+x) for x in "rasw")
    short = {(d,x.a,x.r,x.j) for d in "ra" for x in rows(0,d) if x.k==0}
    assert short == {("a",0,0,"3"),("a",0,0,"s")}
    assert all(hit(0,0,0,0,"w"+x) for x in "sw")
    assert hit(0,0,0,0,"322a")
    r_terminals()
    before_double()
    after_r()
    after_h()
    multiple_r()
    mixed_fan()
    fifth()
    penultimate()
    print("All chorded-factor extensions verified")


if __name__ == "__main__":
    run()
