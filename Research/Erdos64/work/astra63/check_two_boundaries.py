"""Binary polynomials as the bits of nonnegative integers, low bit constant."""
from itertools import combinations,product
from math import comb

def mul(a,b):
    x=0
    while b:
        if b&1:x^=a
        a*=2;b//=2
    return x
def y(k):return sum((comb(k,j)%2)<<j for j in range(k+1))
def phi(k):return (1<<k)^y(k)
def bits(i):
    while i:
        b=i&-i
        yield b.bit_length()-1
        i-=b
def subs(u):
    b=u
    while True:
        yield b
        if not b:break
        b=(b-1)&u

def enumerate_graph(n,E):
    p=[(1<<i)|(1<<j) for i,j in E]
    m=len(E);full=(1<<m)-1
    bd=[0]*(1<<m);v=[0]*(1<<m)
    for i in range(1,1<<m):
        k=i&-i
        bd[i]=bd[i^k]^p[k.bit_length()-1]
        v[i]=v[i^k]|p[k.bit_length()-1]
    return bd,v

def profiles(n,E):
    m=len(E);full=(1<<m)-1
    bd,V=enumerate_graph(n,E)
    obs=[[0]*(1<<n) for _ in range(1<<n)]
    exp=[[0]*(1<<n) for _ in range(1<<n)]
    for a in range(full+1):
        for b in subs(full^a):
            obs[bd[a]][bd[b]]^=y(b.bit_count())<<a.bit_count()
    for a in range(full+1):
        if V[a].bit_count()!=2*a.bit_count():continue
        seen=set(bd[b] for b in subs(full^a))
        if len(seen)<1<<(m-a.bit_count()):continue
        z=y(a.bit_count())<<a.bit_count()
        for d in range(1<<n):
            if (V[a]^d) not in seen:continue
            for w in subs(V[a]&~d):
                for t in subs(d):
                    s=d^t
                    out=mul(z,y((s&~V[a]).bit_count())<<(t&~V[a]).bit_count())
                    exp[w|t][w|s]^=out
    assert obs==exp
    # Partition into minimal supports with even degree off the selected reset sites.
    for L in range(1<<n):
        coeff=0
        for T in subs(L):coeff^=obs[T][T]
        supports=[s for s in range(1,full+1) if not bd[s]&~L]
        minimal=[]
        for s in supports:
            if all(s&h!=h for h in minimal):minimal.append(s)
        dp=[0]*(full+1);dp[0]=1
        for s in minimal:
            for t in subs(full^s):
                dp[t|s]^=mul(dp[t],phi(s.bit_count()))
        guess=0
        for s,o in enumerate(dp):
            if not bd[s]:guess^=o
        assert coeff==guess

def example(E):
    m=len(E);bd,V=enumerate_graph(12,E)
    atoms=[]
    memo=[]
    for s,b in enumerate(bd):
        if not s or b:continue
        if not any(h&s==h for h in atoms):atoms.append(s)
    dil=[0]*13
    sq=[0]*13
    for s,b in enumerate(bd):
        if b:continue
        q=1
        for h in atoms:
            if s&h==h:q=mul(q,phi(h.bit_count()))
        for j in bits(y(s.bit_count())):dil[j]^=q
        for j in bits(q):sq[j]^=q
    print("cycle lengths",sorted(set(h.bit_count() for h in atoms)))
    print("dilation coefficients in x, indexed by u degree",dil)
    print("second split coefficients",sq)
    return min(j for j,f in enumerate(dil) if f),any(sq)

if __name__=='__main__':
    graphs=tests=0
    for n in range(1,6):
        K=list(combinations(range(n),2))
        for k in range(min(len(K),7)+1):
            for E in combinations(K,k):
                profiles(n,E);graphs+=1;tests+=4**n
    print("graphs, tested boundary pairs",graphs,tests)
    G=[(0,2),(0,6),(0,9),(1,2),(1,3),(1,4),(2,8),(3,5),(3,11),
       (4,7),(4,10),(5,7),(5,10),(6,7),(6,8),(8,9),(9,11),(10,11)]
    assert all(sum(i in e for e in G)==3 for i in range(12))
    assert example(G)==(4,False)
    G=[(0,1),(0,3),(0,6),(1,6),(1,8),(2,4),(2,5),(2,10),(3,7),(3,9),(4,7),
       (4,11),(5,8),(5,10),(6,10),(7,9),(8,11),(9,11)]
    assert all(sum(i in e for e in G)==3 for i in range(12))
    assert example(G)==(5,True)
    print("PASS boundary identities and two explicit controls only")
