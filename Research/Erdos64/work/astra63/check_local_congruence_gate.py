"""Small independent translated-menu tests. No dependencies."""
from math import gcd
from functools import reduce

menus=0
sparse=0
residue_tests=0
grid_tests=0
for mask in range(1,1<<10):
    T=[0]+[i+1 for i in range(10) if (mask>>i)&1]
    g=reduce(gcd,T)
    if g>2:
        continue
    menus+=1
    sparse+=all(b-a>2 for a,b in zip(T,T[1:]))
    for u in range(1,50,2):
        reach={0}
        for j in range(u-1):
            reach={(a+b)%u for a in reach for b in T}
            if len(reach)==u:
                break
        assert len(reach)==u
        residue_tests+=1
    # Small finite check only. Use a conservative endpoint loss.
    m=T[-1]
    loss=m*m
    reach=1
    for r in range(1,4*m+5):
        nxt=0
        for t in T:
            nxt|=reach<<t
        reach=nxt
        for j in range(loss+loss%2,r*m-loss+1,2):
            assert (reach>>j)&1
            grid_tests+=1
print("Menus of gcd one or two",menus)
print("Without any pair at difference one or two",sparse)
print("Odd-modulus tests",residue_tests)
print("Interior even sums checked",grid_tests)
