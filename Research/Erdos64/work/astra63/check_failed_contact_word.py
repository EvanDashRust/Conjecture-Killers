"""Menu-level obstruction to a power certificate from a failed side.

All integer sums are independent. The realizations have extra bivalents.
See failed_contact_word.md. Run with python -B.
"""
from itertools import combinations


def interval(a,b):
    return set(range(a,b+1))


def masks(b):
    assert b >= 2048 and b & (b-1) == 0
    S = interval(64,72) | interval(192,200) | {127,251}
    holes = {64*i + (i==4) for i in range(16)}
    holes |= {1,2,6} | {1<<j for j in range(10,b.bit_length())}
    T = interval(b,b+b//64) | interval(3*b,3*b+b//64)
    T |= {2*b-i for i in holes} | {4*b-3}
    H = 17*b//2
    return S,T,H


def bitset(A):
    return sum(1<<a for a in A)


def add(bits,A):
    u = 0
    for x in A:
        u |= bits<<x
    return u


def powers(bits,t=0):
    ans=[]
    p=2
    while p < bits.bit_length()+t:
        if p>=t and (bits>>(p-t))&1:
            ans.append(p)
        p*=2
    return ans


def shifts(bits,rg):
    return [t for t in rg if powers(bits,t)]


def fold_test(S,T,H):
    W = T | {x+H for x in T}
    modes = {0:W, 1:{1}, 2:S, 3:S, 4:{1}, 5:{1}, 6:W}
    pos = [0,1,2,3,4,5,5]
    letters = "WDVVDDW"
    hits=[]
    for i,j in combinations(range(len(pos)),2):
        h=powers(add(bitset(modes[i]),modes[j]),pos[j]-pos[i])
        if h:
            assert set((letters[i],letters[j]))=={"D","W"}
            hits.append((i,j,h))
    assert any(i==5 and j==6 for i,j,_ in hits)
    # Long W arms all diverge. Testing bounded + arbitrary also tests
    # twice a bounded price and both orders of each distinct pair.
    finite = {p+pos[i]+1 for i in range(1,6) for p in modes[i]}
    huge = {p+s for p in W for s in (1,6)}
    assert finite == {3,6,7}|{x+a for x in S for a in (3,4)}
    assert {130,254} <= finite and max(finite)==255
    assert not powers(bitset(finite))
    assert not powers(add(bitset(finite | huge),finite))
    # A divergent arm alone can still have a power.
    huge_arms=powers(bitset(huge))
    assert huge_arms
    print("  power openings (edge indices start at 0)",hits)
    print("  finite prices",len(finite),"bounded certificates 0",
          "powers using diverging W prices",huge_arms)
    return W


def checks(S,T,H,W):
    # At charge convention P+2.
    rawS={x-2 for x in S}
    rawW={x-1 for x in W}
    for A in (rawS,rawW):
        assert all(powers(bitset(A),t) for t in (0,1,2))
        assert any(powers(bitset(A),t) for t in (3,4))
        assert any(powers(bitset(A),t) for t in (5,6,7,8))
    for A,B in ((rawS,rawS),(rawS,rawW),(rawW,rawW)):
        bits=add(bitset(A),B)
        assert all(powers(bits,t) for t in (0,1,2,3))
        assert any(powers(bits,t) for t in (4,5))
        assert any(powers(bits,t) for t in (6,7,8,9))
    # Small multisets with no W. Cases m>=16 follow from interval overlap.
    bits=1
    for m in range(1,16):
        bits=add(bits,rawS)
        assert all(powers(bits,t) for t in range(m+2))
    # Independent finite checks of the ring identity, with W restricted
    # to the old T. This verifies more than the first sixteen V-only rows.
    base=1
    for n in range(7):
        bits=base
        for m in range(20):
            if m+n>=2:
                assert all(powers(bits,t) for t in range(m+n+2))
            bits=add(bits,rawS)
        base=add(base,{x-1 for x in T})
    print("  tested multiset rows",7*20-3)


def body(A,e,d,H=None):
    """Two stems of total d, a fan of paths, and a separate longest path.

    Return the order of the folded two-pole, keeping all subdivisions.
    The fan uses one branch per distinct non-longest length.
    """
    P={x-e for x in A}
    M=max(P)
    P0=P-{M}
    lengths={p-d for p in P0}
    assert d>=2 and min(lengths)>=2
    assert not powers(add(bitset(lengths),lengths))
    assert not powers(bitset(P0),M)
    order=2+(M-1)+d+sum(l-1 for l in lengths)
    if H is not None:
        # b,c are the neighbors of the folded terminal. The new H path
        # between them gives exactly two types of additional cycles.
        assert H>=2 and not powers(1<<H,2)
        assert not powers(bitset(P0),M+H-2)
        order+=H-1
        # The paths to b,c, and between b,c in the trimmed three-pole.
        ab={p-1 for p in P0}|{M-1+H}
        ac={M-1}|{p-1+H for p in P0}
        bc={H}|{p+M-2 for p in P0}
        expected=A|{x+H for x in A}
        assert {p+1+e for p in ab|ac}==expected
        for menu in (ab,ac,bc):
            assert any(a+1 in menu for a in menu)
        assert not powers(bitset(bc),2)
    return order


def small_tree_test():
    # All selections of >=3 actual contacts that have no power opening.
    # A selection with both contacts at 5 already opens at their common base.
    terms=[(0,1,1),(1,1,0),(2,2,1),(3,2,1),(4,1,0),(5,1,0),(5,1,1)]
    openings=((0,1),(0,5),(4,6),(5,6))
    count=0
    for size in range(3,8):
        for sel in combinations(range(7),size):
            if any(i in sel and j in sel for i,j in openings):
                continue
            B=[terms[i] for i in sel]
            (a,e,k),(d,f,l)=B[0],B[-1]
            cost=(max(0,e+B[1][0]-a-k-1)+max(0,f+d-B[-2][0]-l-1)
                  +sum(max(0,v[0]-u[0]-2) for u,v in zip(B[1:-2],B[2:-1])))
            assert cost>=2
            count+=1
    print("non-opening tree sublists with >=3 terminals",count)
    # Every 3- or 4-terminal subtree on the non-D decorations.
    # Represent a single-pole charge as the number of paid joins e.
    arms = [(0,1),(2,2),(3,2),(5,1)]
    def budget(B):
        (i,a),(j,b) = B[0],B[1]
        if len(B)==2:
            return max(0,a+b+j-i-2)
        (l,d),(k,c) = B[-1],B[-2]
        return (max(0,a+j-i-2) + max(0,d+l-k-2)
                + sum(max(0,v[0]-u[0]-2)
                      for u,v in zip(B[1:-2],B[2:-1])))
    for n in [2,3,4]:
        b=[budget(B) for B in combinations(arms,n)]
        assert min(b)>=2
        print("non-D arms",n,"tree budgets",b)



def residue_checks():
    # Units are 1/1024 of K. The uncertainty radius is <=16 per term.
    A={0,-512,-256,-128,-64,-32,320}
    B={a+b for a in A for b in A}
    def dist(x,U):
        return min(min((x-u)%1024,(u-x)%1024) for u in U)
    tests=[(576,B),(-448,B),(-896,B),(-320,A),(-768,A)]
    ds=[dist(x,U) for x,U in tests]
    assert min(ds)>=64
    print("minimum normalized residue separations /1024",ds)
    # The largest remaining shift is 261, under five units at K=65536.
    assert 261*1024 < 5*65536 and 2*16+5<min(ds)


def dense_checks(K,b):
    S,_,_=masks(2048)
    holes = {64*i + (i==4) for i in range(16)}
    holes |= {1,2,6} | {1<<j for j in range(10,b.bit_length())}
    T0=(interval(b,b+K//256) | interval(3*b,3*b+K//256)
        | {2*b-i for i in holes} | {4*b-3})
    rho,d,H=5*K//16,9*K//32,7*K//16
    T=T0|set(range(K+rho,4*b+rho+1,K))
    W=T|{x+H for x in T}
    M=K+rho-1
    P0={x-1 for x in T}-{M}
    fan={x-d for x in P0}
    def hit(A,B,shift):
        if len(A)>len(B):
            A,B=B,A
        power=2
        upper=max(A)+max(B)+shift
        while power<=upper:
            target=power-shift
            if any(target-a in B for a in A):
                return True
            power*=2
        return False
    assert not hit(fan,fan,0)
    assert not hit(P0,{M},0) and not hit(P0,{M},H-2)
    assert not hit({H},{2},0)
    assert not hit(W,W,5)
    assert all(not hit(S,W,t) for t in (2,3,4,5,9,10))
    assert all(not hit({0},W,t) for t in (4,7,8,9,12,13))
    assert hit({0},W,1)
    assert all(hit(S,W,t) for t in (1,6))
    ab={p-1 for p in P0}|{M-1+H}
    ac={M-1}|{p-1+H for p in P0}
    bc={H}|{p+M-2 for p in P0}
    assert {p+2 for p in ab|ac}==W
    def gap(A):
        seq=[0]+sorted(A)
        return max(y-x for x,y in zip(seq,seq[1:]))
    gaps=[gap(A) for A in (ab,ac,bc,W)]
    assert max(gaps)<=4*K
    assert all(any(x+1 in A for x in A) for A in (ab,ac,bc))
    print("dense",K,b,"W size",len(W),"socket and arm gaps",gaps)


if __name__ == "__main__":
    assert __debug__
    residue_checks()
    for K,b in ((65536,1<<22),(131072,1<<24)):
        dense_checks(K,b)
    small_tree_test()
    for b in (2048,4096,8192):
        print("b",b)
        S,T,H=masks(b)
        W=fold_test(S,T,H)
        checks(S,T,H,W)
        print("  degree-relaxed folded orders V W",body(S,2,16), body(T,1,b//64,H))
        for tag,A,B in (("V+V",S,S),("V+W",S,W),("W+W",W,W)):
            print("  shifts",tag,shifts(add(bitset(A),B),range(-4,14)))
