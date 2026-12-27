"""Checks for slot_signed.md. Arithmetic pressure tests, not full poles.
All quoted spectra can be realized with extra bivalents.
"""
from itertools import product,combinations
assert __debug__

def dyadic(x):return x>=4 and not x&(x-1)
def add(A,B):return {x+y for x,y in product(A,B)}
def shift(A,t):return {x+t for x in A}
def hits(A,t):return any(dyadic(x+t) for x in A)
def spans(A):
    R=[]
    for a in sorted(A):
        if R and R[-1][1]==a-1:R[-1][1]=a
        else:R.append([a,a])
    return R
def pole(a,aux=()):
    # S=P+2. A long direct path in parallel with two common stems
    # surrounding several branches. Unit switches on the branch paths.
    h=a//8
    branches=[set(range(a,a+h+1)),{2*a-2},set(range(3*a,3*a+h+1))]
    branches.extend({x} for x in aux)
    b=a//4
    body=[shift(M,-2-b) for M in branches]
    for A in body:
        # Retaining one old edge and adding a length-two bypass per mark.
        assert min(A)>=2*(len(A)-1)+1
        assert len(spans(A))==1
    for M,V in combinations(body,2):
        assert not hits(add(M,V),0)
    S=set.union(*branches)
    # Closing the full P paths by an independent direct path of
    # length max(P) preserves the price list.
    assert not hits(S,max(S)-4)
    P=shift(S,-2)
    assert max(P)>2*min(P)+2
    assert all(hits(P,t) for t in [0,1,2,4])
    return S

def masks():
    a=64;A=16*a
    M=pole(a)
    N=pole(A,(2*A-a,2*A-2*a-1,2*A-2*a-4,2*A-3*a,2*A-4*a))
    print("charged S menus",spans(M),spans(N))
    for name,X,Y,omissions in [('small,small',M,M,[1,2,5]),
                              ('large,large',N,N,[1,2,5]),
                              ('small,large',M,N,[1,2,4,5])]:
        pair=add(X,Y)
        yes=[t for t in range(-4,10) if hits(pair,t)]
        assert all(t in yes for t in [-4,-3,-2,-1])
        assert not set(yes)&set(omissions)
        assert set(yes)&{0,1} and set(yes)&{2,3,4,5}
        print(name,'pair shifts hitting through +9',yes)
    # Every physical crossing of a six-cycle with four exterior
    # decorations to the same apex, on the two opposite arms.
    arms=[(1,M),(2,N),(4,M),(5,N)]
    for (x,X),(y,Y) in combinations(arms,2):
        for l in (y-x,6-(y-x)):assert not hits(add(X,Y),l)
    # Through prices of the whole decorated six-cycle between the two poles.
    R={3}
    for X,offsets in [(add(M,M),[2,4]),(add(N,N),[2,4]),(add(M,N),[2,3])]:
        for d in offsets:R.update(shift(X,d))
    assert all(hits(R,t) for t in range(6))
    print("decorated opposite poles",min(R),max(R),len(R),"all shifts 0..5 hit")
    # Three consecutive marked sites and three neighbors of one center.
    for d in (1,2):assert not hits(add(M,M),d)
    # For n+16m>=256, independent small and large low/high bands
    # already have total width >=2*A. Below that threshold use integer
    # bitsets for the exact sum of n and m uncharged prices.
    def join(bits,V):
        z=0
        for p in V:z|=bits<<(p-2)
        return z
    w=1
    pairs=0;offs=0
    for m in range(16):
        z=w
        for n in range(256-16*m):
            if n+m>=2:
                pairs+=1
                for t in range(n+m+2):
                    offs+=1
                    assert any(1&(z>>(2**k-t)) for k in range(5,17) if 2**k>=t)
            z=join(z,M)
        w=join(w,N)
    print("finite part of mixed ring checks",pairs,"multisets and",offs,"offsets")

def costs():
    # At an external shift t every wide interval pairs with D or V.
    for gap in range(1,4):
        for a in range(1,257):
            assert any(dyadic(x+gap+1) for x in range(a,2*a+5))
        for a,b in product(range(1,65),repeat=2):
            assert any(dyadic(x+gap) for x in range(a+b,2*(a+b)+9))
    # Unconditional three-consecutive rule with W at either end,
    # and three-neighbor rule with two W neighbors.
    charge={'D':(0,1),'W':(1,1),'V':(1,2)}
    def budget(s,g):
        k,t=charge[s]
        return max(0,t+g-k-1)
    for row in product('DWV',repeat=3):
        if 'W' in [row[0],row[2]]:
            assert sum(budget(x,g) for x,g in zip(row,[1,0,1]))<=1
        if row.count('W')>=2:
            assert sum(budget(x,1) for x in row)<=1
    # Marked-pole recurrence, counting only marks strict inside a task.
    for j in range(20):
        for r0 in range(j+2):
            for m1 in range(20):
                for r1 in range(m1+1):
                    assert 12*m1+9*r1+3*r0+3*j+3*(r0+r1+1)<=24*(j+m1)+9
    print('interval, lead, and exact-core costs OK')
if __name__=='__main__':
    costs()
    masks()
