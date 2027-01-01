"""Finite checks of the fixed destination and the five-edge transfer."""
from collections import Counter
C = Counter()
# height, length for the four old possibilities at a source
types = [(4,8),(5,9),(6,8),(6,9)]
assert [(i,j) for i,(h,b) in enumerate(types) for j in range(4)
        if 3+h-2*j==b] == [(3,0)]
for word in ('0001','0011','0012','0013','0101','0111','0112','0113','1111','1112','1113'):
    assert word.count('1')>=1 and word.count('2')+word.count('3')<=1
    for x in range(4):
        if word[x]!='1':
            continue
        opp = word[2:] if x<2 else word[:2]
        assert any(c in '01' for c in opp)
        for c in opp:
            if c not in '01':
                continue
            outer = 2+int(c=='0')+types[int(c)][1]
            assert outer==11
            for k in range(6,12):
                assert 32 in {k+6+2+m+outer for m in range(2,8)}
                C['opposite routes']+=1
for n in range(12,513):
    for j in range(n-4,n):
        assert j-5>2 and j-5<n-5+1
        for k in range(n+1):
            if k in (5,j):
                continue
            assert min(abs(k-5),abs(k-j))>0
            assert any(1<d<n-4 for d in (abs(k-5),abs(k-j)))
            C['two-step index tests']+=1
for k in sorted(C):
    print(k,C[k])
