"""Finite residue, realization and ring checks for failed_forks.md.
Run with python -B check_failed_forks.py. No external modules are needed.
"""
from itertools import combinations_with_replacement


def vsets():
    a=set(range(64,73))|{126,116,137,122}|set(range(192,201))
    b=set(range(1024,1153))|{2046,2044,2042,1984,1919,1916,1856,1792}|set(range(3072,3201))
    return a,b


def dyadics_at(H):
    q=4
    while q<=H:
        yield q
        q*=2


def hit(A,B,t):
    if len(B)<len(A):
        A,B=B,A
    return any(d-t-a in B for d in dyadics_at(max(A)+max(B)+t) for a in A)


def shifts(A,B,rg):
    return {t for t in rg if hit(A,B,t)}


def offsets():
    A,B=vsets()
    forbidden={p+j for p in A|B for j in (1,3)}
    offset={64,128,132,1024,2048,2052}
    pairs=0
    for j in range(16):
        for i in range(256-16*j):
            m,M=i+j,i+16*j
            if m<2:
                continue
            d=next(d for mv in ([0,128] if i else [0])
                   for d in range(64*M+m+1+mv,72*M-2*m-3+mv)
                   if d not in forbidden)
            offset.add(d)
            pairs+=1
    assert offset.isdisjoint(forbidden)
    assert max(offset)<32768
    print("small offset choices",pairs,"distinct offsets including seeds",len(offset))
    return offset


def add(bits,S):
    result=0
    for a in S:
        result|=bits<<a
    return result


def covers(bits,lo,hi):
    # Test each requested t using the bit with index hi-t.
    result=0
    for d in dyadics_at(bits.bit_length()+hi):
        result|=bits>>(d-hi) if d>=hi else bits<<(hi-d)
    target=(1<<(hi-lo+1))-1
    return (result&target)==target


def small_rings():
    A,B=vsets()
    base=1
    fallback=[]
    for j in range(16):
        bits=base
        for i in range(256-16*j):
            m=i+j
            if m>=2 and not covers(bits,-2*m,m+1):
                fallback.append((i,j))
                # Directly allow the contact-edge option on the R copies.
                for a in range(i+1):
                    for b in range(j+1):
                        raw=1
                        for C in [A]*(i-a)+[A|{1}]*a+[B]*(j-b)+[B|{1}]*b:
                            raw=add(raw,C)
                        lo=-2*(m-a-b)
                        assert covers(raw,lo,lo+m+1)
            bits=add(bits,A)
        base=add(base,B)
    print("V/R-only multiplicities requiring individual checks",fallback)


def residues():
    A={0,-512,-256,-128,-64,-32,320}
    B={x+y for x in A for y in A}
    def distance(x,U):
        return min(min((x-u)%1024,(u-x)%1024) for u in U)
    ds=[distance(x,U) for x,U in
        [(576,B),(-448,B),(-896,B),(-320,A),(-768,A)]]
    assert min(ds)>=64
    K=1<<22
    assert 32768*1024<=16*K
    assert 3209*1024<K and 2*16+1<min(ds)
    print("residue distances in 1/1024 units",ds)


def vertex_body(A,shift,M,d,H=None):
    P={x-shift for x in A}
    assert M in P
    P0=P-{M}
    fan={x-d for x in P0}
    assert min(fan)>1 and d>=2
    assert not hit(fan,fan,0)
    assert not hit(P0,{M},0)
    if H is None:
        return None
    assert not hit({H},{0},2) and not hit(P0,{M},H-2)
    ab={p-1 for p in P0}|{M-1+H}
    ac={M-1}|{p-1+H for p in P0}
    bc={H}|{p+M-2 for p in P0}
    assert {p+2 for p in ab|ac}==A|{p+H for p in A}
    return max(max(y-x for x,y in zip([0]+sorted(S),sorted(S))) for S in (ab,ac,bc))


def examples(offset,K,b):
    assert K>=1<<22 and b>=64*K and not (b&(b-1)) and not (K&(K-1))
    A,B=vsets()
    holes=offset|{3,4,6}|{1<<k for k in range(14,b.bit_length())}
    low=set(range(b,b+K//256+1))
    high=set(range(3*b,3*b+K//256+1))
    T=low|high|{5*b//4,11*b//4-1}|{2*b-d for d in holes}
    rho,d,H=5*K//16,9*K//32,7*K//16
    T|=set(range(K+rho,4*b+rho+1,K))
    X0=T|{2*b-1,4*b-2}
    Y0=T|{2*b,2*b-2,4*b-1}
    X=X0|{x+H for x in X0}
    Y=Y0|{x+H for x in Y0}
    # R_A with R_B, or R_A with a single bare D.
    assert not hit(X,Y,2)
    for W in (X,Y):
        assert hit(W,{0},1) and hit(W,{0},2)
        for S in (A,B):
            assert not shifts(W,S,(1,3))
    assert not shifts(A,{0},(1,4,5)) and not shifts(B,{0},(1,5))
    assert not hit(A,B,4)
    assert not hit({1},{1},3) and not hit({1},{1},4)
    assert hit(A,{0},2) and hit(B,{0},2)
    Q=({a-2 for a in A},{p-2 for p in B},A|{1},B|{1},{x-1 for x in X},{y-1 for y in Y})
    for E in Q:
        hs=shifts(E,{0},range(9))
        # A direct terminal edge is the price-two alternative at offset one.
        assert {0,2}<=hs and (1 in hs or 1 in E)
        assert hs&{3,4} and hs&{5,6,7,8}
    for E,F in combinations_with_replacement(Q,2):
        hs=shifts(E,F,range(10))
        assert {0,1,2,3}<=hs and hs&{4,5} and hs&{6,7,8,9}
    vertex_body(A,2,67,16)
    vertex_body(B,2,1027,128)
    gaps=[vertex_body(P,1,K+rho-1,d,H) for P in (X0,Y0)]
    assert max(gaps)<=4*K
    print("K,b",K,b,"W sizes",len(X),len(Y),"maximum socket gaps",gaps)


if __name__=="__main__":
    assert __debug__
    d=offsets()
    small_rings()
    residues()
    examples(d,1<<22,1<<28)
    examples(d,1<<22,1<<31)
    print("both sibling configurations pass the listed controls")
