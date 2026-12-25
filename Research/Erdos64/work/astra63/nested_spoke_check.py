"""Maximum possible losses in the spoke argument. No graph generation.
Intervals [i,j] consist of the endpoint indices and everything between.
A conflicting pair is a noncrossing matching edge of allowed length j-i.
The first recurrence takes a leftmost endpoint; the second packs top-level
intervals by type, applying an unbounded knapsack recursion on their spans.
"""
from functools import lru_cache
from itertools import combinations_with_replacement

def lengths(M):
    vals = [1 << i for i in range(1, M.bit_length())]
    return sorted({x for a,b in combinations_with_replacement(vals,2)
                   for x in (b-a,4*M-a-b) if x>=3 and x & (x-1)})

def best(N,D):
    f=[0]
    for n in range(1,N+1):
        f.append(max([f[-1]]+[1+f[d-1]+f[n-d-1] for d in D if d<n]))
    return f

def pack(N,M):
    # Direct test on all separations. Enumerate endpoint prices independently.
    powers=[p for p in range(2,M+1) if bin(p).count('1')==1]
    bad=[]
    for d in range(3,N):
        if bin(2*d).count('1')==1:
            continue
        if any(len({a,4*M-a,d+b,d+4*M-b})<4
               for a in powers for b in powers):
            bad.append(d)
    f=[0]*(N+1)
    for d in bad:
        score=1+f[d-1]
        for i in range(d+1,N+1):
            f[i]=max(f[i],f[i-d-1]+score)
    return bad,f

def brute(n,D):
    @lru_cache(None)
    def rec(pairs):
        # Distinguish skipping a vertex in this brute-force check by scanning
        # every compatible pair higher than the previous chosen left endpoint.
        y=1+pairs[-1][0] if pairs else 0
        r=len(pairs)
        for i in range(y,n):
            for d in D:
                j=i+d
                if j>=n or any(i==b or j==b or i<b<j for a,b in pairs):
                    continue
                r=max(r,rec(pairs+((i,j),)))
        return r
    return rec(())

if __name__=='__main__':
    print('M    sites   distances    loss_bound   required_loss')
    for j in range(9):
        M=2**j
        N=6*M-1
        D=lengths(M)
        f=best(N,D)
        dd,z=pack(N,M)
        assert dd==D and z==f
        assert f[N]<2*M+1
        for n in range(1,min(N,18)+1):
            assert brute(n,tuple(D))==f[n]
        print('%3d %7d %11d %13d %15d'%(M,N,len(D),f[N],2*M+1))
    print('Two recurrences agree at every prefix. Small matching cross-check passed.')
