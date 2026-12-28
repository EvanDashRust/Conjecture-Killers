"""Exact integer/rational checks for arm_chain_bound.md. No search for hosts.

Run with python -B check_arm_chain.py and assertions enabled. All ceilings
involving logarithms are checked by comparing integer powers instead.
"""
from collections import Counter
from fractions import Fraction as Rat
from itertools import combinations_with_replacement, product
from math import ceil


def clog(base, target):
    """Least nonnegative m with base**m >= target."""
    assert base > 1 and target >= 1
    x = Rat(1)
    m = 0
    while x < target:
        m += 1
        x *= base
    assert base**m >= target and (not m or base**(m-1) < target)
    return m


def constants(R, gamma):
    R, gamma = Rat(R), Rat(gamma)
    E = 1 + clog(1 + 1/(4*R), 4*R)
    return E, ceil(2/gamma + 2*E + 4 + 16*R)


def parameter_checks():
    tests = 0
    for R in map(Rat, [1, Rat(5,4), Rat(3,2), 2, 4, 7]):
        f = 1 + 1/(4*R)
        for gamma in (Rat(1), Rat(1,4), Rat(1,31)):
            E, C = constants(R, gamma)
            for j,t in product((1,2,5,17,257,1000),(1,3,83)):
                n = j + 2*t + 3
                base = ((1+gamma)*j + 2*t)/gamma
                assert base <= 2*n/gamma
                for w in (2, 3, max(2,n//4), n-1, n, n+1, 17*n):
                    count = 1 + clog(f,4*R*max(1,Rat(n,w)))
                    if w > n:
                        assert count == E
                    else:
                        assert 2*w*count <= (2*E+2+16*R)*n
                        assert base + 2*w*count <= C*n
                    tests += 1
    return tests


def price(l, tail=(), d=None):
    return l, tuple(range(l if d is None else d,2*l+2))+tail


bare = (1,(1,))


def absorb(terms, ends, R, gamma, t, counts):
    """Replay the actual menu choice, maintaining the covered interval."""
    E,C = constants(R,gamma)
    j = len(terms)
    n = j + 2*t + 3
    lo = sum(a for a,b in ends)
    hi = sum(b for a,b in ends)
    assert all(a >= 1 and b >= a and 2*a-b <= t for a,b in ends)
    assert len(ends) in (0,2)
    true = sum((1 << x) for x in range(lo,hi+1))
    u = []
    for l,m in terms:
        d,p = m[0],m[-1]
        assert p-2*d >= gamma*p-(1+gamma)
        assert all(0 < y-x <= R*x for x,y in zip(m,m[1:]))
        if (l,m) != bare:
            assert set(range(l,2*l+2)) <= set(m)
        u.append(1 if (l,m) == bare else 2*l+1)
        nxt = 0
        for v in m:
            nxt |= true << v
        true = nxt
    assert (true & 7) == 0
    if any((true >> D) & 1 for D in (1 << i for i in range(2,true.bit_length().bit_length()))):
        counts['excluded by dyadic'] += 1
        return
    counts['valid samples'] += 1
    assert true and len(terms)
    pivot = max(range(j), key=u.__getitem__)
    if u[pivot] == 1:
        assert sum(u) <= C*n
        return
    w0 = terms[pivot][0]+1
    lo += w0-1
    hi += 2*w0-1
    assert hi-lo >= w0
    exc = {pivot}
    paid = 0
    for i,(l,m) in enumerate(terms):
        if i == pivot: continue
        w = hi-lo
        gap = next((x for x,y in zip(m,m[1:]) if y-x > w+1),None)
        d = m[0]
        if gap is None:
            lo += d
            hi += m[-1]
            paid += m[-1]
        else:
            assert w < 4*R*max(w0,n)
            assert gap*R > w
            exc.add(i)
            if 4*R*d <= w:
                assert 4*R*(gap-d) > 3*w and 2*R*(gap-2*d) > w
                lo += d
                hi += gap
                counts['prefix exceptions'] += 1
            else:
                lo += l
                hi += 2*l+1
                counts['chosen interval exceptions'] += 1
            assert 4*R*(hi-lo) >= (4*R+1)*w
    assert hi < 2*lo
    mask = ((1 << (hi-lo+1))-1) << lo
    assert true & mask == mask
    assert paid*gamma <= (1+gamma)*j + 2*t
    assert len(exc) <= 1 + clog(1+Rat(1,4*R),4*R*max(1,Rat(n,w0)))
    if w0 > n:
        counts['reserve wider than n'] += 1
        assert len(exc) <= E
        assert sum(terms[i][1][-1] for i in range(j) if i not in exc) <= C*n
    else:
        assert sum(u[i] for i in exc) <= (2*E+2+16*R)*n
        assert sum(u) <= C*n
    assert sum(sorted(u,reverse=True)[E:]) <= C*n


def menu_checks():
    counts = Counter()
    bank = [price(1), price(2), price(3,(14,)), price(7),
            price(1,(4,5,6,7,20)), price(5,(21,),d=2)]
    for k in (1,2,3):
        for chosen in combinations_with_replacement(bank,k):
            for pad in (4,9,15,25,31,55,63,110):
                for ends in ((), ((1,1),(2,3)), ((3,4),(2,2))):
                    absorb(chosen+(bare,)*pad,ends,2,Rat(1,20),2,counts)
    absorb((price(29),)+(bare,)*4,(),2,Rat(1,30),1,counts)
    absorb((bare,)*7,(),2,Rat(1,30),1,counts)
    assert counts['prefix exceptions'] and counts['chosen interval exceptions']
    assert counts['reserve wider than n']
    return sorted(counts.items())



def omission_scope():
    """Largest u is safe to omit for u, but not necessarily for true p."""
    R,gamma,t = 2,Rat(1,2400),1
    E,C = constants(R,gamma)
    assert (E,C)==(19,4874)
    n = 1780+18+1+1 + 2*t+3
    pivot = price(2400)
    changing = price(1,(9,27,81,243,729,1500) +
                     tuple(2**k+1 for k in range(12,101)))
    small = price(2)
    for l,m in (pivot,changing,small,bare):
        assert m[-1]-2*m[0] >= gamma*m[-1]-(1+gamma)
        assert all(y-x <= R*x for x,y in zip(m,m[1:]))
    # The other terms give one exact interval. The changing term
    # contributes each of its prices separately, with no huge bitset.
    low = pivot[1][0]+18*small[1][0]+1780
    high = pivot[1][-1]+18*small[1][-1]+1780
    assert (low,high)==(4216,6671)
    for x in changing[1]:
        next_power = 1 << ((low+x-1).bit_length())
        assert high+x < next_power
    assert 2401 > n
    assert 4097-1500 > 2401+1
    assert 3+1780 <= C*n < changing[1][-1]
    assert 18*small[1][-1]+1780 <= C*n
    return E,C,n

def chain_constants(F,A,t):
    w = 16*(F+4*A+2*t+8)
    W = (F+1)*w
    Z = 16*(A+t)*W
    multiplier = 16*(t+1)
    K = Z*multiplier**(F+1)
    kstar = 2*K+2
    Q = 16*(A+t)*K
    return w,W,Z,multiplier,K,kstar,Q


def chain_checks():
    params = list(product(range(9), (1,2,7,123), (1,2,17,51)))
    for R,gamma,t in ((1,Rat(1,2),1), (2,Rat(1,20),3), (7,Rat(1,5),17)):
        F,C = constants(R,gamma)
        params.append((F,6*C*t,t))
    ranges = 0
    for F,A,t in params:
        w,W,Z,m,K,kstar,Q = chain_constants(F,A,t)
        assert W == (F+1)*w and w % 4 == 0
        gmin = 3*w//4-F-2
        assert gmin > 2*t+4*A
        assert 2*Z-2*t-t*W > 2*(2*A*W+2*t+4*A)
        assert kstar//2 >= K
        # The smaller power is bigger than Q-t-t*K/2. An upper
        # bound on the power difference is A*K + Z + t + t*K/2.
        assert 2*Q-2*t-t*K > 2*(A*K+Z)+2*t+t*K
        r = Z
        for _ in range(F+1):
            Bmin = (m-3)*r
            assert r >= W and m*r <= K
            assert r+W <= 2*r and (m-1)*r-2*W >= Bmin
            assert 2*(Bmin+1-Z) >= 2*t+2*t*r+Bmin
            assert Bmin <= A*K
            r *= m
            ranges += 1
        assert r == K
    return len(params),ranges


def residual_checks():
    """Four station identities with arbitrary unequal arm lows.

    Intervening length g is built from g unit edges. The station
    numbering in the note is 1,2,3,4. This test uses only the four
    required residuals, allowing more examples than a full chain.
    """
    count = 0
    for t in (1,3,9):
        A = 1
        for a,b,g in product(range(1,5),range(1,5),(2*t+5,2*t+7,2*t+15)):
            assert g > 2*t+4*A
            for x,y,z,h in product((1,2,6,12,23,51),repeat=4):
                L = [x+a+g+z,y+g+b+h,x+a+y,z+b+h]
                P = [1 << ((l-1).bit_length()-1) for l in L]
                e = [l-p for l,p in zip(L,P)]
                widths = [g+min(a,t),g+min(b,t),min(a,t),min(b,t)]
                if any(2*d >= 2*t+w for d,w in zip(e,widths)): continue
                Y = P[0]+P[1]-P[2]-P[3]
                assert Y == 2*g-e[0]-e[1]+e[2]+e[3]
                assert 0 < Y <= 2*g+2*t+4*A
                assert Y % min(P)==0
                count += 1
    assert count
    return count


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print('omission parameter checks',parameter_checks())
    print('menu checks',menu_checks())
    print('omission distinction E,C,n',omission_scope())
    print('chain parameter tuples and scale ranges',chain_checks())
    print('admissible residual quadruples',residual_checks())
