"""Construct and verify the disjoint numerical paths of sparse_models.md.

This also checks finite dense-step claims and the residue arithmetic of
sparse_reach.md. None of the numerical walks is a repeated graph passage.
"""
from collections import Counter
from itertools import combinations,combinations_with_replacement
from math import gcd,comb
from random import Random
from check_deficit import cut


def path_test(S,k,L,words):
    assert len(words)==k
    used=set()
    for w in words:
        assert w and len(w)>=2 and sum(w)==L and set(w)<=S
        x=0
        for v in w[:-1]:
            x+=v
            assert 0<x<L and x not in used,(S,L,words,x)
            used.add(x)


def digits(n,r,d):
    assert n>=0 and 0<=r<=d*n
    return [max(0,min(d,r-d*i)) for i in range(n)]


def ap_test(c,d,h,m,L):
    j=d+((-L*pow(h,-1,m)-d)%m)
    n=(L+h*j)//m
    r=d*n-j
    a=m-d*h
    S=set(range(a,m+1,h))
    if r>=d:
        mid=[m-h*t for t in digits(n-2,j-d,d)]
        words=[[m-b*h]+mid+[m-(d-b)*h] for b in range(d+1)]
        c["single"]+=1
    else:
        e=j-m
        z=n-h
        assert z>=3 and 0<=e<d and 0<=r<d and r+e>=d-1
        k=d-1-r
        words=[[a+s*h]+[a]*(n-2)+[a+(r-s)*h] for s in range(r+1)]
        words+=[[m-x*h,m-(e-k)*h]+[m]*(z-3)+[m-(k-x)*h] for x in range(k+1)]
        c["both"]+=1
        c["overlap"]+=int(e>k)
    path_test(S,d+1,L,words)


def finish(start,end,d):
    assert start<end
    out=[]
    x=start
    while x<end:
        z=min(end-x,d)
        out.append(z)
        x+=z
    return out


def multiple_test(c,d,u,v,L):
    S={u*i for i in range(1,d+1)}|{v}
    i=pow(u,-1,v)*L%v
    j=(L-i*u)//v
    assert j>=1
    if i>=d:
        words=[]
        for z in [*range(d),i]:
            start=([z] if z else []) if z<i else [d]+[1]*(i-d)
            end=finish(z,i,d) if z<i else []
            words.append([x*u for x in start]+[v]*j+[x*u for x in end])
        c['grid']+=1
    elif j==u:
        n=v+i
        words=[[x*u for x in ([z]+finish(z,n,d))] for z in range(1,d+1)]
        words.append([v]+[u]*i+[v]*(u-1))
        c['pure']+=1
    else:
        assert j>u and i+v>=d*(d+1)//2
        c['all_types']+=1
        return
    path_test(S,d+1,L,words)


def mixed(c,u,v,L):
    S={u,v,2*u,2*v,u+v}
    i=pow(u,-1,v)*L%v
    j=(L-i*u)//v
    assert j>=2
    def half(n,a,b):
        return ([[a+b]+[a*x for x in finish(1,n,2)],
                 [2*a]+[a]*(n-3)+[a+b],
                 [a,a+b]+[a*x for x in finish(2,n,2)]])
    def pure(n,a):
        return [[a*z]+[a*x for x in finish(z,n,2)] for z in [1,2]]
    def sides(n,m,a,b):
        line=[a]*n+[b]*m
        return [([a] if z else [])+[sum(line[t:t+2]) for t in range(z,n+m,2)]
                for z in (0,1)]
    if i<=1 and j>=u+2:
        if j>=2*u:
            assert i+v>=4 and j-u>=4
            return
        i+=v
        j-=u
        c["changed"]+=1
    if i>=2:
        words=sides(i,j,u,v)+sides(j,i,v,u)
        words.append([u+v]+[u]*(i-2)+[v]*(j-2)+[u+v])
        c["rectangles"]+=1
    elif i==0:
        assert j==u+1
        words=half(v,u,v)+pure(j,v)
        c["axis_v"]+=1
    elif j==u:
        words=half(u,v,u)+pure(v+1,u)
        c["axis_u"]+=1
    else:
        assert i==1 and j==u+1
        words=half(u+1,v,u)
        words.append([u,2*u,v]+[u*x for x in finish(3,v+1,2)])
        words.append([2*u,v]+[u*x for x in finish(2,v+1,2)])
        c["two_strips"]+=1
    path_test(S,5,L,words)


def last_fail(S,T):
    x=0
    # Independent reachability with the indicated first step.
    for v in S:
        A=1
        for j in range(T//min(S)+1):
            for y in S:
                A|=A<<y
            A&=(1<<(T+1))-1
        x+=(A>>(T-v))&1
    assert x<len(S)
    f,_,_=cut(T,{0},{T},S|{0})
    assert f<len(S)


def models():
    c=Counter()
    rng=Random(717243)
    for d in range(2,21):
        for h in range(1,6):
            m=max(8*d,2*d*h+1)+rng.randrange(40)
            while gcd(m,h)!=1:
                m+=1
            n=(m+d-2)//d
            w=n*(m-d*h)+(d-1)*h
            if d<=6:
                last_fail(set(range(m-d*h,m+1,h)),w)
            for L in range(w+1,w+3*m+1):
                ap_test(c,d,h,m,L)
    print("Arithmetic progression",dict(sorted(c.items())),flush=True)
    c=Counter()
    for d in range(1,11):
        for u in range(2,14):
            v=max(2*d+2,d*(d+1)//2)+rng.randrange(8)
            while gcd(u,v)!=1:
                v+=1
            W=max((v-1)*u,(u-1)*v+(d-1)*u)
            if d<=5:
                last_fail({u*i for i in range(1,d+1)}|{v},W)
            for L in range(W+1,W+3*v+1):
                multiple_test(c,d,u,v,L)
    print("Multiples",dict(sorted(c.items())),flush=True)
    c=Counter()
    for v in range(6,34):
        for u in range(5,v):
            if gcd(u,v)!=1:
                continue
            w=u*v+v-u
            if v<=18:
                last_fail({u,v,2*u,2*v,u+v},w)
            for L in range(w+1,w+3*v+1):
                mixed(c,u,v,L)
    print("Two basic prices",dict(sorted(c.items())),flush=True)


def ordering():
    c=Counter()
    def construct(T,holes):
        if not T:
            return []
        C=max(T)
        if len(T)==1:
            return [C]
        def go(start,tail):
            t=sum(start)
            rem=list(T)
            for x in start:
                rem.remove(x)
            avail={v-t for v in holes if t<v<sum(T)}
            assert len(avail)<len(set(rem)) or not rem
            return list(start)+construct(rem,avail)+tail
        if len(set(T))<len(T):
            c['repeated']+=1
            for x in T:
                if T.count(x)>1 and x not in holes:
                    return go([x],[])
            if C not in holes:
                return go([C],[])
            x=next(x for x in T if x not in holes and C+x not in holes)
            return go([x,C],[])
        L=sum(T)
        t=L-C
        last=max(holes,default=-1)
        if t not in holes or last==t:
            P=construct(T[:-1],{v for v in holes if v<t and v!=last})
            z=0
            for j,x in enumerate(P):
                z+=x
                if z==last:
                    return P[:j]+[C]+P[j:]
            return P+[C]
        y=next(y for y in T[:-1] if not ({t-y,L-y}&holes))
        R=T[:-1]
        R.remove(y)
        return construct(R,{v for v in holes if v<t-y})+[C,y]
    rng=Random(32584)
    for n in range(1,9):
        for T in combinations_with_replacement(range(1,9),n):
            L=sum(T)
            for _ in range(2):
                H=set(rng.sample(range(1,L),len(set(T))-1))
                P=construct(list(T),H)
                assert sorted(P)==list(T)
                assert all(sum(P[:i]) not in H for i in range(1,len(P)))
                c['instances']+=1
    print("Jump order",dict(sorted(c.items())),flush=True)


def dense():
    c=Counter()
    for m in range(4,18):
        for r in range(1,(m-2)//2+1):
            H=set(range(1,r))|{2*r-1}
            L=m+2*r-1
            D=set(range(m+1))-H
            U={0}|{L-x for x in H}
            V=U|set(range(r,2*r-1))
            assert L not in {a+b+d for a in U for b in V for d in D}
            assert L+1-len(U)-len(V)==len(D)-2
            c["lower"]+=1
            if m>=max(3*r+2,4*r-1):
                for missing in combinations(range(1,m),r):
                    D=set(range(m+1))-set(missing)
                    for t in range(2*r,3*r-1):
                        f,_,_=cut(m+t,{0},{m+t},D)
                        assert f==m-r
                        c["strip"]+=1
            if m in (3*r,3*r+1):
                a=1+m%3
                D=set(range(m+1))-set(range(a,m,3))
                L=m+3*r-2
                T=set(range(0,L+1,3))
                assert all(L-x-y not in D for x in T for y in T)
                assert L+1-2*len(T)==len(D)-2
                c["period_three"]+=1
    print("Dense thresholds",dict(sorted(c.items())),flush=True)


def bounds():
    c=Counter()
    for d in range(2,501):
        N=d+1
        B=8*N
        m=10**6*N**6
        assert m>d*(4*d*B**4+d+4)
        assert m> (6*B*B+d+4)*d*(100*N*N*d+1)
        for h in range(1,d+1):
            for x in range(1,d//h+1):
                j=d-h*x
                if j>=h:
                    continue
                if j>0:
                    assert h*j*(x-1)+j*j>0
                else:
                    if x>1 and h>1 and (h,x)!=(2,2):
                        assert h*(x-1)>x
                c["layer"]+=1
        for r in range(d):
            q=10**6*N**5
            m=q*d+r
            w=[q*(m-2)+1,q*(m-1),q*m+r-1][min(2,r)]
            wa=((m+d-2)//d)*(m-d)+d-1
            wb=(m-1)*((m-1)//d)
            if r==0:
                wb=max(wb,q*(m-2)+1)
            assert max(wa,wb)==w
            if d==4 and not m%2:
                t=m//2
                assert w==t*(t-1)+1
            c["residues"]+=1
    print("Effective inequalities",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    models()
    ordering()
    dense()
    bounds()
