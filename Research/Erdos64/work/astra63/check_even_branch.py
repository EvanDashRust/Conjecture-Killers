"""Finite propagation with distance 14 checked only at protected D sites.

No project imports. Masks are sets of depths 0..14 encoded in low bits.
"""
from functools import lru_cache
from itertools import combinations_with_replacement

CAP = (1 << 15) - 1
SHORT = (1 << 2) | (1 << 6)


@lru_cache(None)
def reflected(mask):
    return int(f"{mask:015b}"[::-1], 2)


def pair(x, y, full=False):
    a,p,w,_ = x
    b,q,v,_ = y
    a,b,p,q = ((z << 1) & CAP for z in (a,b,p,q))
    r = reflected(a)
    if ((r >> 8) | (r >> 12)) & b:
        return None
    if (reflected(p) & b) or (r & q) or (full and r & b):
        return None
    return a | b, p | q, False, w and v


def letter(x, w, protected=False, full=False):
    a,p,u,t = x
    if w and (u or t):
        return None
    a,p = ((z << 1) & CAP for z in (a,p))
    if w:
        return a,p,True,False
    if (a & SHORT) or ((a if full or protected else p) & (1 << 14)):
        return None
    return a | 1, p | int(protected), False, False


def attached():
    H = {(1,0,True,False)}
    while True:
        U = {letter(x,w,full=True) for x in H for w in (True,False)}
        V = {pair(x,y,full=True) for x,y in combinations_with_replacement(H,2)}
        nxt = (H | U | V) - {None}
        if nxt == H:
            break
        H = nxt
    assert len(H) == 13
    return {(a,a & ~1,w,t) for a,_,w,t in H}


def weaker(x,y):
    a,p,u,t=x
    b,q,v,z=y
    return a & b == a and p & q == p and u <= v and t <= z


def minima(states):
    out=[]
    def weight(x):
        return x[0].bit_count()+x[1].bit_count()+x[2]+x[3]
    for x in sorted(states, key=weight):
        if not any(weaker(y,x) for y in out):
            out.append(x)
    return set(out)


def advance(current,H,deeper):
    U={letter(x,w,deeper) for x in current for w in (True,False)}
    V={pair(x,y) for x in current for y in H}
    return minima((U|V)-{None})


def edges(S,H,strong):
    B=set()
    for length in range(2,18,2):
        U=S
        for position in range(1,length):
            deep=strong and (1 < position < length-1)
            U=advance(U,H,deep)
        B |= U
    return minima(B)


def propagate(strong):
    H=attached()
    S={(0,0,False,False)}
    counts=[]
    for _ in range(15):
        E=edges(S,H,strong)
        S=minima({pair(x,y) for x,y in combinations_with_replacement(E,2)} - {None})
        counts.append((len(E),len(S)))
        if not S:
            break
    assert not S and len(counts)==(7 if strong else 11)
    print("no 14-cycle" if strong else "girth at least 12", counts)


def field_check():
    for a in range(1 << 15):
        original = [j for j in range(15) if (a>>j)&1]
        for j in range(15):
            r = reflected(a)
            assert bool((1<<j) & r) == (14-j in original)
            assert bool((1<<j) & ((r>>8)|(r>>12))) == any(
                i+j in (2,6) for i in original)
    print("mask against single depth", (1<<15)*15)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    field_check()
    print("full attached tree states",len(attached()))
    propagate(False)
    propagate(True)
    print("PASS. Finite propagation only.")
