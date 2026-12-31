"""Finite local geometry and exponent controls. No N, extraction or limit theorem is certified."""
from itertools import combinations, product
from random import Random
from fractions import Fraction

def edge(a,b):
    return (a,b) if a < b else (b,a)

def joined(n,edges):
    A = [set() for _ in range(n)]
    for a,b in edges:
        A[a].add(b)
        A[b].add(a)
    return A

def flood(A,S):
    S=set(S)
    while S:
        V={S.pop()}
        stack=list(V)
        while stack:
            w=stack.pop()
            for t in A[w].intersection(S):
                S.remove(t)
                V.add(t)
                stack.append(t)
        yield V

def paths(A,starts,goals,interior):
    def shoot(q):
        for v in A[q[-1]]:
            if v in q: continue
            if v in goals:
                yield q+[v]
            if v in interior:
                yield from shoot(q+[v])
    for s in starts:
        yield from shoot([s])

def pedges(q):
    return {edge(u,v) for u,v in zip(q,q[1:])}

def sides(A,W,T):
    same=list(paths(A,T,T,W))
    covered=set()
    for q in same:
        covered.update(pedges(q))
    return set(T)|{x for q in same for x in q},covered

def pairs_control(n):
    W=set(range(n))
    inside=list(combinations(W,2))
    trials=rigid=direct=inside_cases=0
    for flags in product((0,1),repeat=len(inside)):
        R={e for e,f in zip(inside,flags) if f}
        if len(list(flood(joined(n,R),W)))!=1: continue
        for a,b in product((1,2),repeat=2):
            L=set(range(n,n+a))
            B=set(range(n+a,n+a+b))
            for bits in product(range(1,1<<n),repeat=a+b):
                X=R|{(u,n+i) for i,x in enumerate(bits) for u in W if (x>>u)&1}
                G=joined(n+a+b,X)
                TX,U=sides(G,W,L)
                TY,V=sides(G,W,B)
                free=X-U-V
                trials+=1
                if not free: continue
                for q in paths(G,L,B,W):
                    if not (pedges(q)&free): continue
                    rigid+=1
                    assert not (TX&TY)
                    j=max(i for i,x in enumerate(q) if x in TX)
                    k=min(i for i,x in enumerate(q) if x in TY)
                    assert j<k
                    assert set(q[:j+1])<=TX and set(q[k:])<=TY
                    assert not (pedges(q[:j+1])&free or pedges(q[k:])&free)
                    if j+1==k:
                        direct+=1
                        continue
                    middle=next(Z for Z in flood(G,W-TX-TY) if q[j+1] in Z)
                    assert set(q[j+1:k])<=middle
                    bd={y for x in middle for y in G[x]}-middle
                    assert bd=={q[j],q[k]}
                    assert pedges(q[j:k])&free
                    inside_cases+=1
    return trials,rigid,direct,inside_cases

def core(A,T,sites):
    out=set(T)
    for q in paths(A,T,T,sites-T):
        out.update(q)
    return out

def recut_control():
    rng=Random(77377)
    success=arms=direct=0
    for _ in range(4000):
        k=rng.randint(3,7)
        p=set(range(k))
        vertices=set(range(k+3))
        E={(i,i+1) for i in range(k-1)}
        E.update(e for e in combinations(vertices,2) if rng.random()<.09)
        G=joined(k+3,E)
        T=core(G,p,vertices)
        G=joined(k+3,E)
        for x in range(len(G)):
            G[x]&=T
        before=len(G)
        B={i for i in T if rng.random()<.35}
        if not B: continue
        Z={before,before+1}
        green=set()
        E={e for e in E if set(e)<=T}
        j=before+2
        for x in B:
            z=rng.choice(sorted(Z))
            if rng.random()<.5:
                E.add(edge(x,z));green.add(edge(x,z));direct+=1
            else:
                E.add(edge(x,j));E.add(edge(j,z));green.add(edge(x,j))
                j+=1
        S={i for i in T if rng.random()<.27}
        G=joined(j,E)
        keep=T-S
        T2=core(G,p-S,keep)
        if T2&B or not T2: continue
        success+=1
        for W in flood(G,(T|set(range(before+2,j)))-T2-S):
            boundary={y for x in W for y in G[x]}-W
            if not boundary&T2: continue
            if not any(set(g)&W for g in green): continue
            assert len(boundary&T2)==1
            assert boundary&S and boundary&Z
            x=next(iter(boundary&T2))
            assert any(pedges(q)&green for q in paths(G,{x},Z,W))
            arms+=1
    return success,arms,direct

def ladder():
    count=0
    for n in range(3,14):
        # Left and right rail coordinates 0,...,2n-2, tips at even values.
        # Side 2 at even positions represents a point in an open rung.
        pts=[(i,s) for i in range(2*n-1) for s in (0,1)]
        pts.extend((i,2) for i in range(0,2*n-1,2))
        for (i,s),(j,t) in combinations(pts,2):
            if j<i: i,s,j,t=j,t,i,s
            g=j//2-i//2
            if g<3: continue
            a=s if s<2 else 0
            b=t if t<2 else 1
            seq=list(range(i//2+1,j//2))
            if (len(seq)%2)!=(a^b): seq.pop()
            assert len(seq)>=g-2
            q=[(i,s)]
            if s==2:q.append((i,a))
            last=i
            for r in seq:
                q.extend((x,a) for x in range(last+1,2*r+1))
                q.extend(((2*r,2),(2*r,1-a)))
                a=1-a;last=2*r
            assert a==b
            q.extend((x,b) for x in range(last+1,j+1))
            if t==2:q.append((j,t))
            assert q[-1]==(j,t) and len(q)==len(set(q))
            count+=1
    return count

def continuations():
    count=0
    for n in range(3,16):
        for i,j in combinations(range(1,n),2):
            for z in range(-1,n+1):
                if z in (i,j):continue
                if z==-1 or z>i:
                    prefix=list(range(i+1))+['x1','inside',z]
                    nxt=z
                else:
                    prefix=list(range(z+1))+['inside','x1']+list(range(i,j+1))+['x2']
                    nxt='x2'
                assert prefix[-1]==nxt
                assert len(prefix)==len(set(prefix))
                if z!=n: assert n not in prefix
                count+=1
    return count

def constants():
    count=0
    for k in range(27):
        a=Fraction(1,1<<k)
        d=a*a/10**6
        b=a*d/1000
        assert 2*d < (a/2)**2/1000
        assert 2*b < (a/4)**2/1000
        assert (1+4/a)*b<d/4
        assert (1+8/a)*a/10**4<Fraction(1,2)
        assert a**4/10**14<a*b/10**4
        count+=1
    return count

if __name__=='__main__':
    for n in range(1,4):
        print('open-set order',n,'graphs, crossings, direct, internal',*pairs_control(n))
    print('old to new cuts sampled, inherited arms, direct trials',*recut_control())
    print('ladder connector placements',ladder())
    print('continuation placements',continuations())
    print('fixed expansion scale tests',constants())
    print('PASS finite controls only')
