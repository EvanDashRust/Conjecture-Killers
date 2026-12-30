"""Switch and repeated-strip checks for p_dimer.md."""
from collections import Counter
from itertools import product

def pairs(A):
    if not A:yield [];return
    for i,y in enumerate(A[1:],1):
        for sub in pairs(A[1:i]+A[i+1:]):yield [(A[0],y),*sub]

def cycles(n,left,swaps):
    # B and T are -1,-2. Each visit uses a far and near half-edge in this order.
    P={v:v for v in range(-2,2*n)}
    def root(x):
        while P[x]!=x:x=P[x]
        return x
    def join(a,b):P[root(a)]=root(b)
    for first,last in ((0,left),(left,n)):
        x=-1
        for i in range(first,last):
            join(x,2*i)
            x=2*i+1
        join(x,-2)
    hit=set()
    for i,j in swaps:
        hit.update([i,j])
        for x in range(2):join(2*i+x,2*j+x)
    for i in set(range(n))-hit:join(2*i,2*i+1)
    return len({root(v) for v in P})

def check():
    count=Counter()
    for y in range(6):
        for A in pairs(list(range(2*y))):
            for t in range(2*y+1):
                same=[p for p in A if p[1]<t or p[0]>=t]
                inv=[(a,b) for a in A for b in A if a[0]<b[0] and a[1]>b[1]]
                if same:
                    assert cycles(2*y,t,same[:1])==1
                    count['same arm']+=1
                elif inv:
                    assert cycles(2*y,t,inv[0])==1
                    count['inversion']+=1
                else:
                    assert cycles(2*y,t,A)==y+1
                    count['nested']+=1
    print('switches',dict(count))
    for g,d,t in product(range(20),repeat=3):
        if g<=d+t and not any(-t<=g-3*i<=d for i in range(g+1)):
            assert (g,d,t)==(1,0,1)
    for a in (2,3):
        misses=[]
        for n in range(2,10):
            S={a+2*(n-1)+j+3*i for j in range(2) for i in range(n)}
            if not S&{4,8,16,32,64}:misses.append(n)
        assert misses==([3,9] if a==2 else [5])
        print('pivot minimum',a,'misses through nine',misses)
    for y in range(1,1001):
        k=1<<(5*y+5*(y//3)+3).bit_length()
        if k<6*y+8:
            assert (k,y)==(16,2)
            assert all(a+b+c!=k-1 for a,b,c in product([5,*range(10,16)],
                [5,*range(10,16)],[3,*range(9,16)]))
            k*=2
        assert (2*k+2)%3<=1 and (2*k+2)//3<=k-2-2*y
    print('nested thresholds through 1000 repetitions')

if __name__=='__main__':check()
