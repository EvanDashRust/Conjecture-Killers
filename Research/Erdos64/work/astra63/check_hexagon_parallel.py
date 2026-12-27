"""All local configurations for the loopless hexagon quotient theorem.

Python 3.10+, no external packages. Never use -O. The cap on compressed
ages follows from the two arithmetic lemmas in the accompanying proof.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product

assert __debug__
LATE = 12
GAP = 21
LAST = LATE+2*GAP+3
ORDINARY = (1,2,4,5)


def distance(i,j=0):
    return min((i-j)%6,(j-i)%6)


@lru_cache(None)
def hit(n,a,b):
    # n turns, a distances two and b distances three.
    assert 0 <= a and 0 <= b and a+b <= n
    lo = 2*n+a+2*b
    hi = 6*n-a-2*b
    d = 1 << (lo-1).bit_length()
    return a%2==0 and d<=hi and (a>0 or lo%4==0)


def literal(n,a,b):
    costs = {0}
    for j in range(n):
        x = 2 if j<a else 3 if j<a+b else 1
        costs = {p+u for p in costs for u in (x+1,7-x)}
    return any(p>=4 and not p&(p-1) for p in costs)


def ranges():
    # A run of k successive old turns, containing at most two incomplete pairs.
    for k in range(21,46):
        for old in range((k-1)//2,(k+2)//2+1):
            for t in (2,3,4,5):
                for a in range(t+1):
                    for b in range(t-a+1):
                        if (old+a)%2==0:
                            assert hit(k+t,old+a,b) and literal(k+t,old+a,b)
    # A single return. Here g-1 turns start next to the end of the path.
    for g in range(LATE,22):
        for old in {(g-1)//2,g//2}:
            for t in (2,3):
                for a in range(t+1):
                    for b in range(t-a+1):
                        if (old+a)%2==0:
                            assert hit(g-1+t,old+a,b) and literal(g-1+t,old+a,b)
    for n in range(2,15):
        for a in range(n+1):
            for b in range(n-a+1):
                assert bool(hit(n,a,b))==literal(n,a,b)
    print("Single returns from age",LATE,"and joint returns beyond gap",GAP,"checked to analytic cutoff")


def options():
    # Record = age, socket of the landing edge, turn to older path edge,
    # number of twos strictly between that age and the end.
    for i in range(1,LAST+1):
        for t,f in product((1,2),range(1,6)):
            if i%2 or f!=t:
                yield i,f,t,(i-1)//2 + int(i%2==0 and t==1)


ROWS = tuple(options())
FULL = (1<<len(ROWS))-1


def segment(x,y):
    # The old path portion of the circuit between these landings.
    (i,f,t,z),(j,g,u,w) = sorted((x,y))
    if i==j:
        if t!=u or f==g:
            return None
        d = distance(f,g)
        return 1,int(d==2),int(d==3)
    if f==t or ((i-1)//2==(j-1)//2 and t==u):
        return None
    a = w-z-(t==2)
    assert 0<=a<=j-i-1
    p,q = distance(f,t),distance(g)
    return j-i+1,a+(p==2)+(q==2),(p==3)+(q==3)


@lru_cache(None)
def relation(word):
    # Possible partner records for each record after adding the turn word
    # at the new vertices and/or the current path end.
    ans = [0]*len(ROWS)
    for i,j,x,a,b in BASE:
        if not hit(x+len(word),a+word.count(2),b+word.count(3)):
            ans[i] |= 1<<j
            ans[j] |= 1<<i
    return ans


BASE = [(i,j,*S) for i,j in combinations(range(len(ROWS)),2)
        if (S:=segment(ROWS[i],ROWS[j])) is not None]


def direct(u):
    return (u,),(),(u,)


def patterns():
    # A group consists of the ordinary sockets reaching one fresh site,
    # their respective sockets there, and the still unexplained exits there.
    def groups(rem):
        if not rem:
            yield ()
            return
        s = rem[0]
        for tail in groups(rem[1:]):
            yield (direct(s),)+tail
        for k in range(len(rem)):
            for extra in combinations(rem[1:],k):
                v = (s,)+extra
                adj = [(i,j,distance(v[i],v[j])) for i,j in combinations(range(len(v)),2)]
                for perm in permutations(range(1,6),k):
                    if perm and perm[0]>3:
                        continue
                    u = (0,)+perm
                    if any(distance(u[i],u[j])==d for i,j,d in adj):
                        continue
                    out = { (t+sign*(3-distance(x)))%6
                            for x,t in zip(v,u) for sign in (-1,1) }-set(u)
                    other = tuple(x for x in rem if x not in v)
                    for tail in groups(other):
                        yield ((v,u,tuple(sorted(out))),)+tail
    yield from groups(ORDINARY)


def signature(shape):
    return ' '.join(''.join(map(str,v))+(':'+''.join(map(str,u)) if u else '')
                    for v,u,out in shape)


def arms(shape):
    # Each exit can be reached via any of its group's seams when forming
    # a test circuit; phase constraints are not needed on these alternatives.
    for i,(v,u,out) in enumerate(shape):
        for x in out:
            routes = [(s,(distance(t,x),)) for s,t in zip(v,u)] if u else [(x,())]
            yield (i,x,tuple(routes))


@lru_cache(None)
def single(routes):
    ok = 0
    for k,(i,f,t,z) in enumerate(ROWS):
        for s,tail in routes:
            word = (distance(s),distance(f))+tail
            if hit(i-1+len(word),z+word.count(2),word.count(3)):
                break
        else:
            ok |= 1<<k
    return ok


@lru_cache(None)
def compatible(words):
    m = [FULL]*len(ROWS)
    for word in words:
        m = [u&v for u,v in zip(m,relation(word))]
    return m


def joint(left,right):
    i,x,first = left
    j,y,second = right
    if i==j:
        return relation((distance(x,y),))
    words = {tuple(sorted((distance(u,v),)+s+t)) for u,s in first for v,t in second}
    return compatible(tuple(sorted(words)))


def placements(shape):
    exits = tuple(arms(shape))
    n = len(exits)
    pairs = {(i,j):joint(exits[i],exits[j]) for i,j in combinations(range(n),2)}
    pos = [None]*n
    def rec(domains):
        if not domains:
            yield tuple(pos)
            return
        x,i = min((mask.bit_count(),i) for i,mask in domains.items())
        if not x:
            return
        values = domains[i]
        while values:
            first = values&-values
            k = first.bit_length()-1
            values ^= first
            child = {}
            for j,mask in domains.items():
                if i==j:
                    continue
                allowed = mask & pairs[min(i,j),max(i,j)][k]
                if not allowed:
                    break
                child[j] = allowed
            else:
                pos[i] = ROWS[k]
                yield from rec(child)
    yield from rec({i:single(a[-1]) for i,a in enumerate(exits)})


def edges(shape,places):
    # Site 0 is v, positive labels are ages, -1,-2,... are new sites.
    out = []
    marks = {0:(0,0)}
    j = 0
    for index,(v,u,tips) in enumerate(shape):
        if u:
            for s,f in zip(v,u):
                out.append(((0,s),(-index-1,f),(1,)))
        for x in tips:
            i,f,t,z = places[j]
            j += 1
            assert marks.setdefault(i,(t,z))==(t,z)
            out.append(((-index-1 if u else 0,x),(i,f),(1,)))
    assert j==len(places)
    return out,marks


def expand(out,marks):
    seq = sorted(marks)
    for i,j in zip(seq,seq[1:]):
        k = j-i-1
        if k+1 > GAP:
            continue
        a = marks[j][1]-marks[i][1]-(marks[i][0]==2)
        assert 0<=a<=k
        costs = {2*k+1+a+2*x+4*y for x in range(a+1) for y in range(k-a+1)}
        out.append(((i,marks[i][0]),(j,0),tuple(sorted(costs))))
    return out


def dyadic(E):
    # All links have private interiors and the costs count edges.
    sites = {i for (i,_),(j,_),_ in E} | {j for (i,_),(j,_),_ in E}
    num = {x:i for i,x in enumerate(sorted(sites))}
    def index(v):
        return num[v[0]]*6+v[1]
    k = 6*len(sites)
    g = [[(i//6*6+(i+s)%6,(1,)) for s in (1,5)] for i in range(k)]
    target = sum(1<<j for j in (4,8,16,32,64,128,256))
    special = []
    for x,y,choice in E:
        u,v = index(x),index(y)
        assert len(g[u])==len(g[v])==2 and u//6!=v//6
        g[u].insert(0,(v,choice))
        g[v].insert(0,(u,choice))
        special.append((u,v,choice))

    def walk(previous,v,used,mask):
        for w,choices in g[v]:
            if w==previous:
                continue
            if w==start:
                for t in choices:
                    ok = (mask<<t)&target
                    if ok:
                        return (ok&-ok).bit_length()-1
            elif not (used>>w)&1:
                val = 0
                for t in choices:
                    val |= mask<<t
                ans = walk(v,w,used|(1<<w),val)
                if ans:
                    return ans
        return 0

    for start,v,ch in special:
        ans = walk(start,v,(1<<v)|(1<<start),sum(1<<i for i in ch))
        if ans:
            return ans
    return 0


def filtered(row):
    by_socket = dict(zip(ORDINARY,row))
    for v,(i,f,t,z) in by_socket.items():
        # A suffix reversal. A second edge hitting age i-1 on socket 3
        # already uses the new endpoint's opposite socket.
        if i%2==0 and distance(v)+distance(f,t)==3:
            if any(j==i-1 and g==3 for j,g,u,w in row):
                return "reverse"
        # Change the last two turns using a direct edge to age two.
        if i==2 and t==1 and f==3 and distance(v)==2:
            return "prefer"
        if i==2 and t==2 and distance(f,t)==1:
            if any(j==1 and g==4 and u==1 and distance(v,y)==2
                   for y,(j,g,u,w) in by_socket.items()):
                return "swap"
    return None


def initial():
    fans = list(patterns())
    assert len(fans)==111
    count = Counter()
    unblocked = Counter()
    remaining = set()
    for shape in fans+[tuple(direct(x) for x in range(1,6))]:
        label = ("new" if any(c for _,c,_ in shape) else
                 "full" if len(shape)==5 else "direct")
        for row in placements(shape):
            count[label] += 1
            answer = dyadic(expand(*edges(shape,row)))
            if not answer:
                assert label=="direct", (shape,row)
                # This holds for every longest complete path, irrespective of the tie-break.
                assert any(i>=2 and (z+(distance(f)==2)+(distance(p)==2))%2
                           for p,(i,f,t,z) in zip(ORDINARY,row))
                why = filtered(row)
                unblocked[why or "rest"] += 1
                if not why:
                    r = tuple(x[:3] for x in row)
                    remaining.add(min(r,r[::-1]))
    print("Group shapes",len(fans),"plus the five-direct test")
    print("Physical checks by class",sorted(count.items()))
    print("Four direct returns with no immediate witness",sorted(unblocked.items()))
    print("Terminal rows up to reflection",len(remaining))
    return remaining

def terminal_checks(remainder):
    A = {((1,4,1),(5,3,t),(1,3,1),(2,5,2)) for t in (1,2)}
    def family(a):
        return ((a+2,3,1),(a+1,4,1),(a,5,2),(a+3,3,2))
    expected = A | {family(a) for a in range(1,LAST-2,4)}
    assert expected==remainder
    print("A and B rows",len(A)+1,"far rows",len(expected)-len(A)-1)
    nc = Counter()
    for row in sorted(A|{family(1)}):
        t1 = next(t for i,f,t in row if i==1)
        b = 2*t1
        used = {0,t1} | {f for i,f,t in row if i==1}
        assert b not in used
        assert (3*t1)%6 in used
        # An alternative ending of the same last-pair type would have
        # the same forced sockets at age one, with reversed normalization.
        assert any((b-f)%6 in used-{0,t1} for i,f,t in row if i==1)
        # Distinct paths through v from age 1 to age 2 have both signs.
        f2 = next(f for i,f,t in row if i==2)
        p2 = next(x for x,(i,f,t) in zip(ORDINARY,row) if i==2)
        parallel = [(0,0)] + [(x,f) for x,(i,f,t) in zip(ORDINARY,row) if i==1]
        signs = {(distance(x,p2)+distance(b,f)+distance(3-t1,f2))%2
                 for x,f in parallel}
        assert signs=={0,1}
        # At j>=24 the long-gap argument applies. For smaller j check
        # every other possible seam at the alternative exit of age one.
        fixed = [(i,f,t,(i-1)//2+int(i%2==0 and t==1)) for i,f,t in row]
        shape = [direct(s) for s in ORDINARY]
        for rec in ROWS:
            j,f,t,z = rec
            if not 2<=j<=23:
                continue
            if any(segment(r,rec) is None for r in fixed):
                continue
            joins,marks = edges(shape,fixed)
            marks[j] = t,z
            joins.append(((1,b),(j,f),(1,)))
            price = dyadic(expand(joins,marks))
            assert price, (row,rec)
            nc[price]+=1
    print("Alternative seam at age one",sum(nc.values()),sorted(nc.items()))


def joint_gaps():
    # Two odd returns, compared through the branching turn of distance two.
    miss = set()
    for g in range(1,GAP+1):
        k = g-1
        for old in range(max(0,(k-1)//2),min(k,(k+2)//2)+1):
            for extra in range(3):
                for more in range(extra+1):
                    for l,r in product((1,2,3),repeat=2):
                        a = old+1+more+(l==2)+(r==2)
                        b = (l==3)+(r==3)
                        if not a%2 and not literal(g+2+extra,a,b):
                            miss.add((extra,g))
    assert miss == {(0,1),(0,4),(0,10),(1,3),(1,9),(2,2),(2,8)}
    print("Odd-pair gap table",sorted(miss))


if __name__=="__main__":
    ranges()
    joint_gaps()
    terminal_checks(initial())
