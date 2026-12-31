"""Controls for long_subdivision_core.md and subdivision_expansion.md.

Combinatorial and numerical spot checks. No asymptotic claims are certified.
No third-party dependencies.
"""
from collections import Counter
from itertools import combinations
from random import Random
from math import sqrt

def cut_number(n, edges):
    masks = [0]*n
    for a,b in edges:
        masks[a] |= 1<<b
        masks[b] |= 1<<a
    near = [0]*(1<<n)
    best = n
    for s in range(1,1<<n):
        lo=s&(-s)
        near[s] = near[s^lo] | masks[lo.bit_length()-1]
        k=s.bit_count()
        if k*2<=n:
            best=min(best,(near[s]&~s).bit_count()/k)
    return best

def matching(edges, values):
    used=set()
    out=[]
    for a,b in sorted(edges,key=lambda e:-abs(values[e[0]]-values[e[1]])):
        if a not in used and b not in used:
            used.update((a,b))
            out.append((a,b))
    return out

def scalar_test(rng, n, edges, rate, count):
    f=[rng.randrange(-40,41) for _ in range(n)]
    d=sorted(f)[n//2]
    mat=matching(edges,f)
    ell=[0]*n
    for a,b in mat:
        ell[a]=ell[b]=abs(f[a]-f[b])
    for a,b in edges:
        assert abs(f[a]-f[b])<=ell[a]+ell[b]
    for sign in (1,-1):
        g=[max(0,sign*(v-d)) for v in f]
        l=sum(max(0,a-b)**2 for a,b in zip(g,ell))
        r=sum((a+b)**2 for a,b in zip(g,ell))
        assert (1+rate)*l<=r+1.e-6
        for t in range(max(g)+1):
            S={i for i in range(n) if g[i]-ell[i]>t}
            N=S | {v for a,b in edges for u,v in ((a,b),(b,a)) if u in S}
            assert all(g[v]+ell[v]>t for v in N)
            assert len(N)>=(1+rate)*len(S)-1.e-7
            count["scalar_layers"]+=1

def sparse_test(rng,n,edges,count):
    rate=cut_number(n,edges)
    assert rate>0
    for _ in range(4):
        scalar_test(rng,n,edges,rate,count)
    z=[[float(i==j)-1/n for j in range(n)] for i in range(n)]
    def norm():
        return sum(v*v for row in z for v in row)
    support=set()
    prev=norm()
    for r in range(1,1000):
        u=[rng.gauss(0,1) for _ in range(n)]
        proj=[sum(a*b for a,b in zip(u,row)) for row in z]
        m=matching(edges,proj)
        support.update(m)
        gain=0.
        for i,j in m:
            gain+=sum((a-b)**2 for a,b in zip(z[i],z[j]))/2
            z[i]=z[j]=[(a+b)/2 for a,b in zip(z[i],z[j])]
        cur=norm()
        assert abs(prev-cur-gain)<1.e-7
        count["matching_steps"]+=1
        if cur<=1/16:
            assert cut_number(n,support)>=1/(4*r)
            count["sparse_graphs"]+=1
            return
        prev=cur
    raise AssertionError("averaging failed")

def random_stack(rng, count):
    # A dense connector together with explicitly separate end neighborhoods.
    # Irregular permanent losses exercise the backtracking and re-entry rule.
    q=24
    r=24
    alive=set(range(2*q*r))
    neighborhoods=[]
    for i in range(r):
        neighborhoods.append([list(range((2*i+j)*q,(2*i+j+1)*q)) for j in range(2)])
    used=[]
    unseen=list(range(r))
    rng.shuffle(unseen)
    stack=[]
    def pop():
        i,entry,_,before=stack.pop()
        del used[before:]
        count["pops"]+=1
    def U(i,side):
        return neighborhoods[i][side]
    def check():
        assert len(used)==len(set(used)) and not (set(used)&alive)
        for i,_,exit_side,_ in stack:
            assert U(i,exit_side)[0] in used
    while unseen:
        i=unseen.pop()
        if any(not set(U(i,j))&alive for j in (0,1)):
            continue
        while stack:
            k,side,out,_=stack[-1]
            if set(U(k,out))&alive:
                break
            pop()
        before=len(used)
        if stack:
            k,side,out,_=stack[-1]
            S=U(k,out)
            j=next(j for j,a in enumerate(S) if a in alive)
            if j>=2:
                count["through_removed"]+=1
            used.extend(S[1:j+1])
        entry=rng.randrange(2)
        T=U(i,entry)
        k=next(j for j,a in enumerate(T) if a in alive)
        used.extend(reversed(T[:k+1]))
        # One long edge represented by its abstract endpoint pair.
        used.append(U(i,1-entry)[0])
        alive.difference_update(used)
        stack.append((i,entry,1-entry,before))
        if rng.random()<.45:
            alive.difference_update(U(i,1-entry))
        for _ in range(rng.randrange(1,8)):
            if alive:
                alive.remove(rng.choice(sorted(alive)))
        check()
        count["pushes"]+=1
    check()
    count["stack_trials"]+=1

def main():
    rng=Random(2026123102)
    count=Counter()
    for n in range(4,12):
        for k in range(12):
            E={tuple(sorted([i,(i+1)%n])) for i in range(n)}
            E.update(e for e in combinations(range(n),2) if rng.random()<(k+1)/12)
            sparse_test(rng,n,sorted(E),count)
    for _ in range(160):
        random_stack(rng,count)
    # Power exponents treated as upper estimates, in L or Z as indicated.
    assert 1700-20>1500 and 5000-3-1700>300
    assert 1722+3<1740 and 1740*1000<10**8
    for u,v in [(10,100),(300,800),(3000,9000)]:
        assert u+.05-v < -89
    assert 150-20-.01>100 and 1500-600-.01>800
    assert 1700-9>1600 and 1800 > 1700+4
    assert 2100-1800-.02>160 and 3000-2100-.02>0
    for k,v in sorted(count.items()):
        print(k,v)

if __name__=="__main__":
    main()
