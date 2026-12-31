"""Finite marked skeleton geometry and reflected interval arithmetic."""
from itertools import combinations
from random import Random

def edge(a,b):
    return (min(a,b),max(a,b))

def graph(n,E):
    T=[set() for _ in range(n)]
    for a,b in E:
        T[a].add(b)
        T[b].add(a)
    return T

def piece(T,u,drop=frozenset()):
    seen={u}
    q=[u]
    for v in q:
        for w in T[v]-drop-seen:
            seen.add(w)
            q.append(w)
    return seen

def connected(T,V):
    return bool(V) and V==piece(T,min(V),set(range(len(T)))-V)

def paths(T,u,v,avoid=frozenset()):
    if u in avoid or v in avoid:return
    def go(P,w):
        if w==v:
            yield tuple(P)
            return
        for z in T[w]:
            if z not in P and z not in avoid:
                yield from go(P+[z],z)
    yield from go([u],u)

def cycles(T):
    ans=set()
    for u,xs in enumerate(T):
        for v in xs:
            if v<=u:continue
            for Q in paths(T,u,v):
                if len(Q)<3:continue
                ans.add(frozenset([edge(*t) for t in zip(Q,Q[1:])]+[(u,v)]))
    return ans

def geometry(n):
    V=set(range(n)); complete=list(combinations(V,2))
    counts=[0]*7
    for num in range(len(complete)-3*n//2+1):
        for omit in combinations(complete,num):
            E=set(complete)-set(omit)
            T=graph(n,E)
            if min(map(len,T))<3:continue
            if not all(connected(T,V-set(pair)) for pair in combinations(V,2)):continue
            e=(0,1)
            if e not in E or len(T[0])!=3 or len(T[1])!=3:continue
            counts[0]+=1
            C=cycles(T)
            for g in E-{e}:
                shared=bool(set(e)&set(g))
                a,b=g
                F=E-{e,g}
                H=graph(n,F)
                assert connected(H,V)
                bridges={f for f in F if not connected(graph(n,F-{f}),V)}
                assert len(bridges)<=1 and (not shared or bridges)
                counts[1+int(bool(bridges))]+=1
                counts[3]+=shared
                disj=set()
                for x,y in (g,g[::-1]):
                    for P in paths(H,0,x):
                        for Q in paths(H,1,y,set(P)):
                            disj.add(frozenset(edge(*uv) for z in (P,Q) for uv in zip(z,z[1:])))
                assert disj=={q-{e,g} for q in C if e in q and g in q}
                assert set().union(*disj)==F-bridges
                assert disj
                M=max(map(len,disj))
                assert M>0
                for cyc in C:
                    if e not in cyc and g not in cyc:
                        assert not cyc&bridges
                        assert len(cyc)<=7*M
                if not bridges:continue
                h=next(iter(bridges))
                T0=graph(n,F-bridges)
                A=piece(T0,0); B=V-A
                for y in (e,g,h):
                    assert len(set(y)&A)==len(set(y)&B)==1
                for W in (A,B):
                    assert len(W)==1 or (
                        len(W)>=3 and all(connected(T0,W-{v}) for v in W)
                        and len(set(e+g+h)&W)==3)
                for cyc in C:
                    if e in cyc:continue
                    assert (g in cyc)==(h in cyc)
                    if g not in cyc:continue
                    counts[4]+=1
                    for W in (A,B):
                        x=next(iter(set(g)&W))
                        y=next(iter(set(h)&W))
                        section=frozenset(f for f in cyc if set(f)<=W)
                        opts={frozenset(edge(*pair) for pair in zip(P,P[1:])) for P in paths(T0,x,y)}
                        assert section in opts
                        counts[5]+=int(x==y)
                        counts[6]+=len(opts)
    print("order",n,"root skeletons, no bridge, bridge, shared, closing cycles, trivial, options",*counts)
    return counts

def reflection():
    rng=Random(3476)
    tests=0
    for h in (200,500,1000,4000):
        for _ in range(400):
            p=rng.randrange(1,h*20)
            u=rng.randrange(0,p)
            D=4
            while D<u+h:D*=2
            c=max(0,D-u-2*h)
            assert c<=p
            a=rng.randint(max(0,c-h//20),min(p,c+h//20))
            assert 19*h/20<=D-u-a<=41*h/20
            m=h//40
            B=h//40+1
            intervals=[]
            for s in range(u,u+h//10+1):
                z=s+rng.randrange(1,B+1,2)
                w=z if (s-a)%2 else s
                assert (w+a)%2==0 and w+2*m<=u+h//5
                R=[(D-a-w-2*k)//4 for k in range(m+1) if (D-a-w-2*k)%4==0]
                assert R==list(range(max(R),min(R)-1,-1))
                assert len(R)>=m//2 and min(R)>=1 and max(R)<=h
                for r in (min(R),max(R)):
                    assert (D-a-4*r-w)%2==0 and w<=D-a-4*r<=w+2*m
                intervals.append(set(R))
                tests+=1
            allR=set().union(*intervals)
            assert len(intervals)<=len(allR)*(B+1)*(2*m+1)
    print("reflected paired runs",tests)

def mixed_clocks():
    rng=Random(907)
    tested=hits=0
    for _ in range(300):
        # Exact small analogues. Thin moves have arbitrary positive cost.
        p=5000
        axis=0; positions=[]; thin=[]
        for i in range(1200):
            if rng.randrange(60)==0:
                move=rng.randrange(1,12)
                thin.append((axis,axis+move))
            else:
                move=2
                if i%5==0: positions.append(axis)
            axis+=move
        W=axis
        r0={W-i for i in positions}
        u=rng.randrange(0,p-300)
        D=4
        while D<u+W:D*=2
        a=max(0,D-u-2*W)
        R=set()
        for w0 in range(u,u+W//10):
            w=w0+((a-w0)%2)
            for r in range((D-a-w)//2-40,(D-a-w)//2+1):
                y=D-a-2*r
                assert 1<=r<=W and w<=y<=w+80 and (y-w)%2==0
                if r in r0:
                    assert W+a+W+y-2*(W-r)==D
                    hits+=1
                R.add(r)
                tested+=1
        bad=set()
        for i,j in thin:bad.update(range(W-j,W-i+1))
        assert len(R&r0)>=len(R-bad)//10-2*(1+len(thin))
    print("mixed movements, tested coordinates, sampled binary hits",tested,hits)

if __name__=="__main__":
    C=[geometry(n) for n in range(4,7)]
    assert all(sum(C[i][j] for i in range(len(C)))>0 for j in range(7))
    reflection()
    mixed_clocks()
    print("PASS finite controls only")
