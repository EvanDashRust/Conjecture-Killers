"""Integer-only discharging certificate for H7A quotient girth at least eight."""
from functools import lru_cache
from itertools import combinations_with_replacement,permutations,product
from pathlib import Path
import json

BAD={1,3,5,6,7}
def unpack(m):return frozenset(i for i in range(1,8) if abs(m)&(1<<i))
def encode(a):return sum(1<<i for i in a)
def compatible(x,y):return not any(a+b in BAD for a in x for b in y)
def join(a,b):return frozenset(t+1 for t in a|b if t<7)
ROOT=Path(__file__).parent


def main():
    # Build the actual alphabet from set operations instead of SAT/LP states.
    Z={frozenset(),frozenset({1})}
    while True:
        Y=Z|{join(x,y) for x,y in combinations_with_replacement(Z,2) if compatible(x,y)}
        if Y==Z:break
        Z=Y
    H=sorted({-2}|set(map(encode,Z)))
    data=json.loads((ROOT/'twist_space7_integer.json').read_text())
    P={(x,y):z for x,y,z in data}
    def transfer(i,j):return P.get((i,j),0)-P.get((j,i),0)
    def check(flag,incoming,outgoing):
        assert 24*flag+sum(transfer(i,j) for i,j in zip(incoming,outgoing))<=3
    validated=set()
    for a,b,c in combinations_with_replacement(H,3):
        old=(a,b,c);x,y,z=map(unpack,old)
        if not (x|y|z)&BAD:
            for nxt in set(permutations([-2,-2,2])):
                check(1,old,nxt);validated.add((1,tuple(sorted(zip(old,nxt)))))
        if sum(v==-2 for v in old)<=1 and compatible(x,y) and compatible(y,z) and compatible(z,x):
            nxt=tuple(map(encode,[join(y,z),join(z,x),join(x,y)]))
            check(0,old,nxt);validated.add((0,tuple(sorted(zip(old,nxt)))))
    assert len(H)==20 and len(validated)==597
    print('verified 43 integer transfers on',len(H),'messages and',len(validated),'local stars')
    return H,P

if __name__=='__main__':
    assert __debug__
    main()
