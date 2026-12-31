"""Controls for plain_terminal_shadow.md. Standard Python."""
from itertools import combinations

if not __debug__:
    raise RuntimeError("enable assertions")


def powers(h):
    return {pow(2,i,h) for i in range(h,h*2)}


def forbidden(h,i):
    return {(p+shift)%h for p in powers(h) for shift in (-2*i,0,2*i)}


def permitted(h,i,t):
    taboo = forbidden(h,i)
    opts = {1}|{pow(2,j,h) for j in range(2,2*h+2)}
    return {a for a in opts if 2*(t+a)%h not in taboo}


def hasrun(m, omitted, i, j):
    L = [(omitted+t)%m for t in range(1,m)]
    return (i in L and j in L and L.index(i)+j-i == L.index(j))

for r in range(3,251,2):
    h=4*r
    for i in (1,h//2-1):
        assert not permitted(h,i,0)
        assert not permitted(h,i,1)
    if r>=5:
        m = 4*r
        power_set=powers(8*r)
        for i in (3,7,m-3,m-7):
            j = min(i,m-i)
            assert not permitted(8*r,i,0)
            assert not permitted(8*r,i,j)
            assert not ({pow(2,x,8*r) for x in range(2,2*r+6)}-{z for z in range(8*r)
                        if 2*z%(8*r) in power_set})
        for omitted in range(m):
            assert hasrun(m,omitted,3,7) or hasrun(m,omitted,m-7,m-3)
print("positions: odd parts through 249")

# Enumerate the H=24 sets from scratch by growing in increasing order.
def sets(old,pool,taboo):
    yield old
    for pos,a in enumerate(pool):
        if (a+a)%24 in taboo or any((a+x)%24 in taboo for x in old):
            continue
        yield from sets(old+[a],pool[pos+1:],taboo)


opts = [1,4,8,16]
n=0
for S in sets([], list(range(24)), forbidden(24,2)):
    n+=1
    for e in (0,1):
        assert not all(any((t+p)%24 in S for p in opts) for t in range(e,24,2))
assert permitted(24,2,0) == {1}
for j in range(12):
    assert hasrun(12,j,2,3) or hasrun(12,j,9,10)
print("H=24 admissible station sets",n)

for s in range(1,33):
    for i,n in combinations(range(55),2):
        if (n-i)%2:
            continue
        k=(i+n)//2
        P=4096
        assert (P-2*s*(k-i))+(P+2*s*(n-k)) == 2*P
print("midpoint identities through row 54, strides through 32")
