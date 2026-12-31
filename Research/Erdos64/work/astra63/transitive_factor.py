"""Finite angle checks for transitive_factor.md. Python 3.10+, no packages.

Costs are lengths of true physical passages. A k-gon turn of angular
distance d has lengths d and k-d, and the seam is one more. Adjacency
inside a polygon is never counted as a second seam.

E and Delta below are the finite outputs used from low_even_pressure.md.
Run check_low_even_pressure.py separately to reproduce that input.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd

PARAMS = {
    # (alphabet size b, recent distinctness r, E, Delta)
    10: (3, 3, (1,), (1,2,3,5,6)),
    12: (5, 4, (1,2,5), (1,2,3,4,5,11,12)),
    14: (6, 5, (1,2,3), (1,2,3,4,5,9,10,22)),
    18: (7, 5, (1,2,3), (*range(1,9),17)),
    20: (7, 4, tuple(range(1,8)), (*range(1,9),15)),
    22: (8, 5, tuple(range(1,7)), (*range(1,8),14)),
    24: (10, 7, tuple(range(1,6)), (*range(1,8),12,13)),
    26: (11, 8, tuple(range(1,6)), (*range(1,8),11,12)),
    28: (11, 6, tuple(range(1,7)), (*range(1,12),23,24)),
    30: (12, 7, (1,2,3,4,5,10), (*range(1,11),22)),
}

def dist(k, x, y):
    v = (x-y) % k
    return min(v, k-v)

def signs(k, a):
    return (a,) if 2*a == k else (a,k-a)

def safe(k, bits):
    if bits & ((1 << k)-1):
        return False
    return not any((bits >> (1 << i)) & 1 for i in range(2, bits.bit_length().bit_length()))

def circuit(k, turns, seams=None):
    assert all(0 < d <= k//2 for d in turns)
    bits = 1 << (len(turns) if seams is None else seams)
    for d in turns:
        bits = (bits << d) | (bits << (k-d))
    return safe(k, bits)

@lru_cache(20000)
def rotations(f):
    return tuple(sorted({u[i:]+u[:i] for u in (f,f[::-1]) for i in range(len(f))}))

def rep(f):
    return rotations(f)[0]

def branch_pairs(k, u, v):
    # Triangle records (signed position at X, at Y, angle at third).
    i,j,a = u
    h,l,b = v
    return i != h and j != l and circuit(k, [dist(k,i,h),a,dist(k,j,l),b])

def four_branches(k, records):
    seq = [(0,0,None)] + records
    for ids in combinations(range(len(seq)),4):
        def choices(side):
            q = sorted(ids, key=lambda j: seq[j][side])
            for r in [q, q[1:]+q[:1]]:
                pairs = [(r[0],r[1]),(r[2],r[3])]
                cost = sum((seq[v][side]-seq[u][side]) % k for u,v in pairs)
                yield {frozenset(e) for e in pairs}, cost
        for (U,x),(V,y) in product(choices(0),choices(1)):
            # Distinct perfect matchings on four elements make one cycle.
            if U != V and not circuit(k,[seq[j][2] for j in ids if j],
                                        x+y+8-int(0 in ids)):
                return False
    return True

def possible_triangle(k, f):
    roles = sorted(set(permutations(f)))
    def search(i, records):
        if i == len(roles):
            return four_branches(k,records)
        a,b,c = roles[i]
        for x,y in product(signs(k,a),signs(k,b)):
            p = x,y,c
            if all(branch_pairs(k,p,t) for t in records) and search(i+1,records+[p]):
                return True
        return False
    return search(0,[])

def ring(k, a, b):
    # a occurs twice in (a,a,b). This also covers a doubled (a,a,a).
    assert 2*a < k
    n = k // gcd(k,a)
    choices = (dist(k,a,-a),) if a == b else {dist(k,a,b),dist(k,a,-b)}
    for h in choices:
        if not circuit(k,[h]*n):
            continue
        for r in range(1,n):
            first,last = a,b
            if not circuit(k,[first,last,dist(k,0,r*a)]+[h]*(r-1)):
                break
        else:
            return True
    return False

def triangles(k):
    single, double = [], []
    for f in combinations_with_replacement(range(1,k//2+1),3):
        if not circuit(k,f) or not possible_triangle(k,f):
            continue
        a,b,c = f
        if a == c:
            if a%2 or 2*a == k:
                single.append(a)
            if 2*a < k and branch_pairs(k,(a,a,a),(k-a,k-a,a)) and ring(k,a,a):
                double.append(a)
        else:
            assert a == b or b == c, (k,f)
            repeated, lone = b, (c if a == b else a)
            if lone%2 == 0 and 2*lone != k:
                continue
            assert not ring(k,repeated,lone), (k,f)
    return single,double

def two_visits(k,a):
    # Two disjoint matched pairs in a single central polygon.
    for j in range(2,k,2):
        X,Y = {0,a},{j,(j+a)%k}
        if X & Y:
            continue
        order = sorted(X | Y)
        for t in (0,1):
            u,v,w,z = order[t:]+order[:t]
            if (u in X) == (v in X):
                continue
            arcs = (v-u)%k + (z-w)%k
            if not circuit(k,[a]*4,6+arcs):
                return False
    return True

def extra_fan(k,a,b,c):
    # Repeated translated two-edge passages between neighbors at
    # step b, first and last angles a,c.
    for turn in distances(k,a,c):
        assert any(not circuit(k,[dist(k,0,r*b),a,c]+[b]*r+[turn]*(r-1))
                   for r in (2,3))

def positions(bits):
    while bits:
        v = bits & -bits
        yield v.bit_length()-1
        bits ^= v

def add(A,B):
    result = 0
    for j in positions(B):
        result |= A << j
    return result

def push(state,M):
    x,y = state
    return add(x,M[0]) | add(y,M[2]), add(x,M[1]) | add(y,M[3])

def matrices(k,a):
    out = {}
    for v in range(1,k):
        if v == a:
            continue
        # Incoming direct/alternate ports are 0,a. Outgoing direct is v.
        opposite = (v+(-1)**v*a)%k
        assert len({0,a,v,opposite}) == 4
        menu = []
        for i,j in product((0,1),repeat=2):
            h = dist(k,(0,a)[i],(v,opposite)[j])
            local = (1<<h) | (1<<(k-h))
            seam = (1<<(a+2)) | (1<<(k-a+2)) if j else 2
            menu.append(add(local,seam))
        out.setdefault(dist(k,0,v),set()).add(tuple(menu))
    return out

def closed(options):
    x,y = (1,0), (0,1)
    for m in options:
        x,y = push(x,m),push(y,m)
    return x[0] | y[1]

def adjusted(k,options,f):
    # True means at least one local orientation assignment survives.
    return any(safe(k,closed(choices)) for choices in product(*(options.get(d,()) for d in f)))

def distances(k,p,q):
    return {dist(k,p,v) for v in (q,-q)} - {0}

def packet(k,f,S):
    # X--Y central edge. Role (a,b,c,d) on X,Y,R,L. The new
    # neighbors L,R are at signed angular positions x,y at X,Y.
    def compatible(A,B):
        (a,b,c,d),x,y = A
        (e,f,g,h),p,q = B
        if x == p and y == q:
            return (a,b,c,d) == (e,f,g,h)
        if x == p:
            return any(rep((s,c,dist(k,y,q),g)) in S for s in distances(k,d,h))
        if y == q:
            return any(rep((s,d,dist(k,x,p),h)) in S for s in distances(k,c,g))
        # Cross-identifications are impossible without a common
        # neighbor of X and Y on one of the tested quadrilaterals.
        return circuit(k,[c,d,g,h,dist(k,x,p),dist(k,y,q)])

    def extend(todo, used):
        if not todo:
            return True
        (role,u,v),*rest = todo
        a,b,c,d = role
        for x,y in product([u] if u else signs(k,a),[v] if v else signs(k,b)):
            record = role,x,y
            if not all(compatible(record,z) for z in used):
                continue
            nxt = used+[record]
            agenda = rest.copy()
            if a%2 == 0:
                need = (a,d,c,b)
                if not any(z == need and i == k-x for z,i,j in nxt):
                    agenda.insert(0,(need,k-x,0))
            if b%2 == 0:
                need = (c,b,a,d)
                if not any(z == need and j == k-y for z,i,j in nxt):
                    agenda.insert(0,(need,0,k-y))
            if extend(agenda,nxt):
                return True
        return False
    return extend([(role,0,0) for role in rotations(f)],[])

def quads(k,a):
    # With a==0 ignore any matching. Used only when there are
    # no triangles or the only triangles have all angles k/2.
    if a:
        opts = matrices(k,a)
    else:
        opts = range(1,k//2+1)
    S = set()
    for f in product(opts,repeat=4):
        if f != rep(f) or not circuit(k,f):
            continue
        if a and sum(f)%2 == 0 and not adjusted(k,opts,f):
            continue
        S.add(f)
    while True:
        P = {f for f in S if packet(k,f,S)}
        if P == S:
            return P
        S = P

def short_match(k,a):
    M = set().union(*matrices(k,a).values())
    def robust(bits):
        # A block with this arithmetic progression absorbs the
        # remaining at most two separate strings of polygon turns.
        for lo in positions(bits):
            till = lo
            while (bits>>(till+2))&1:
                till += 2
            if till-lo >= k-4 and till-2*lo >= k+2:
                return True
        return False

    for U,V in product(M,repeat=2):
        x = list(positions(push(U[:2],V)[0]))
        assert x[-1] >= 2*x[0]
        assert max(v-u for u,v in zip(x,x[1:])) <= k-2
    short = set()
    states = {(1,0)}
    for j in range(1,12):
        states = {s for u in states for m in M for s in [push(u,m)] if not robust(s[0])}
        if j>=4:
            short.update(x for x,y in states)
        if j>=5:
            assert all(next(positions(x))%2 or not safe(k,x) for x,y in states)
        if not states:
            break
    assert not states
    for x,y in combinations_with_replacement(short,2):
        z = add(x,y)
        assert next(positions(z))%2 or not safe(k,z)
    return j,len(short)

def no_twelve(S):
    # No triangle at 12, so the only possible positive even rank
    # is 5. At that rank exactly two different distances are
    # available for the terminal rule.
    k = 12
    options = set()
    for w in word(k,6):
        for c in range(1,7):
            if (sum(w)+c+7)%2 or not circuit(k,w+(c,)):
                continue
            other = set(range(1,6))-set(w[:4])
            assert len(other)==1
            options.add((w[0],other.pop()))
    assert options == {(4,1),(5,1)}

    # The odd class has three members. Test two adjacent gaps i,j
    # measured in path edges (the first rank is translated to zero).
    @lru_cache(None)
    def corners(mid,terminal):
        if len(mid)==1:
            return {(p,q) for p,q in product(range(1,7),repeat=2)
                    if rep((p,mid[0],q,terminal)) in S}
        return {(p,q) for p,q in product(range(1,7),repeat=2)
                if (sum(mid)+terminal+p+q+len(mid)+3)%2 == 0
                and circuit(k,mid+(p,q,terminal))}
    for x,t in options:
        for A,B,C in permutations((-x,t,-t)):
            for i,j in [(2,2),(2,3),(3,2)]:
                for w in word(k,i+j-1):
                    first = corners(w[:i-1],dist(k,A,B))
                    second = corners(w[i:],dist(k,B,C))
                    outside = corners(w,dist(k,A,C))
                    for p,q in first:
                        for r,s in second:
                            assert (p,s) not in outside or r not in distances(k,q,w[i-1])

def no_fourteen(S):
    assert all(f.count(7)==1 or (
        f.count(7)==2 and len(set(f))==3 and
        (f[0]==f[2]==7 or f[1]==f[3]==7)) for f in S)
    residual = {f for f in S if f.count(7) < 2}
    types = {(1,6),(3,2),(3,6),(5,4)}
    assert residual == {rep((a,b,7,b)) for a,b in types}
    for a,b in types:
        assert any(not circuit(14,[dist(14,0,l*b),a,7]+[7-a]*(l-1)+[b]*l)
                   for l in range(1,14//gcd(14,b)))

def word(k,n):
    b,r,_,_ = PARAMS[k]
    def rec(w):
        if len(w)==n:
            yield w
        else:
            for x in range(1,b+1):
                if x in w[-r+1:]:
                    continue
                if len(w)>=r-1 and not any((k//2-z)%2 for z in w[-r+1:]+(x,)):
                    continue
                yield from rec(w+(x,))
    yield from rec(())

def pentagon(k,a,S):
    assert (k,a) == (18,9)
    # The suffix of rank three would have four distinct assigned turns.
    # One shortcut into an even quadrilateral is ruled out separately.
    b,r,_,_ = PARAMS[k]
    assert r>=4
    assert not S
    M = matrices(k,a)
    for w in combinations(range(1,b+1),4):
        for x in range(1,k//2+1):
            if (sum(w)+x+5)%2 or not circuit(k,w+(x,)):
                continue
            for perm in permutations(w):
                assert not adjusted(k,M,perm+(x,)), (k,a,x,perm)

def subsets(S,D,before=(0,)):
    # positive indices given by S. Include rank zero for both classes.
    if not S:
        yield before
        return
    v,*R = S
    yield from subsets(R,D,before)
    if all(v-u in D for u in before) and not (v-1 in before and v-2 in before):
        yield from subsets(R,D,before+(v,))

def large(k,a,S):
    b,r,E,D = PARAMS[k]
    T = {j for f in S if sum(f)%2==0 for j in rotations(f)}
    # Through rank two a suffix would allow three distinct assigned
    # angles. Rank one would use an equilateral triangle.
    E = [i for i in E if i>1 and (i!=2 or any(
        len(set(f[:3]))==3 and max(f[:3])<=b for f in T))]
    D = [i for i in D if i!=2 or T]
    if k == 18:
        pentagon(k,a,S)
        E = [i for i in E if i!=3]

    # H contains (p,q,s,u), three consecutive path distances
    # forced by ranks i,i+1,i+3,i+4, plus terminal angle u.
    H = set()
    for u,x,q,y in T:
        for p,s in product(distances(k,a,x),distances(k,a,y)):
            if max(p,q,s)<=b and len({p,q,s})==3:
                H.add((p,q,s,u))

    def valid(indices):
        starts = [i+1 for i in indices if all(i+j in indices for j in (1,3,4))]
        def go(index,seen):
            if index==len(starts):
                return True
            q = starts[index]
            for h in H:
                if any((h[i]==v)!=(p==q+i) for p,v in seen.items()
                       for i in range(3) if abs(p-(q+i))<r):
                    continue
                if go(index+1,seen|{q+i:h[i] for i in range(3)}):
                    return True
            return False
        return go(0,{})

    even = max(len(p)-1 for p in subsets(E,D) if valid(p))
    odd = max(len(p) for p in subsets(D,D) if valid(p))
    need = 2*min(b-r+1,sum((k//2-x)%2 for x in range(1,b+1)))
    assert even+odd<need,(k,a,even,odd,need)
    return even,odd,need

def run():
    for k in PARAMS:
        single,double = triangles(k)
        survivors = [a for a in single if a%2 and two_visits(k,a)]
        print("k",k,"singles",single,"doubles",double,"odd after two visits",survivors)
        assert survivors == ([k//2] if k in (14,18,30) else [])
        assert not any(a%2 for a in double)
        if k in (14,18,30):
            assert not any(a%2==0 for a in single)
            if double:
                assert (k,double) == (18,[6])
                assert not circuit(k,[9,3,9,3,3,3,3])
        if k in (10,12,14):
            S = quads(k,0)
            assert not double
            assert all(2*d == k and k==12 for d in single if d%2==0)
            print("  no even triangle, initial quadrilateral signatures",len(S))
            if k==10:
                assert S == {(5,5,5,5)}
            elif k==12:
                assert S == {(3,6,3,6),(6,6,6,6),(2,2,2,2)}
                extra_fan(k,2,2,2)
                S.remove((2,2,2,2))
                no_twelve(S)
            else:
                assert all(f.count(7) or f==(1,2,5,2) for f in S)
                assert not any(f[0]==f[2]==1 or f[1]==f[3]==1 for f in S)
                extra_fan(k,1,2,5)
                S.discard((1,2,5,2))
                no_fourteen(S)
        for a in survivors:
            S = quads(k,a)
            if k==14:
                assert not S
                print("  a",a,"last row, short spectra",short_match(k,a))
            else:
                print("  a",a,"quad count",len(S),"rank caps and demand",large(k,a,S))

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions")
    run()
