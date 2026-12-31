"""Bookkeeping for high_payment.md. No compactness constants are computed."""
from itertools import combinations_with_replacement

def rounded(j):
    return 2-(j+1)//2
def pos(j):
    return max(0,rounded(j))
def intrinsic(L,j):
    return pos(j)-max(0,(j-L+1)//2)

for phi in (rounded,pos):
    assert all(phi(x+y)>=phi(x)+phi(y)-2 for x in range(201) for y in range(201))
print("ordinary and capped cost at all splits in 0..200 each: passed")
assert intrinsic(8,16)<2*intrinsic(8,8)-2
print("internal split at 8,8 with L=8:",intrinsic(8,16),2*intrinsic(8,8)-2)
paid=0
for L in range(4,205):
    for j in range(1,905):
        a=intrinsic(L,j)
        assert rounded(j)<=a<=pos(j)
        assert 0<=intrinsic(L,j-1)-a<=1
        if j>L:
            assert 2*a<=L-j
            assert 2*(a-rounded(j))>=L-5
            paid+=1
print("paid sites tested",paid)
cnt=0
for L in range(4,30):
    for p in (L+1,L+2,5*L+1,100*L):
        for u in range(1,6):
            for y in combinations_with_replacement(range(1,6),u):
                t=sum(y)
                for phi in (rounded,lambda j:intrinsic(L,j)):
                    h=sum(phi(p*z) for z in y)
                    assert 2*h<=L*t-p*t
                    cnt+=1
print("common-label tests",cnt)
