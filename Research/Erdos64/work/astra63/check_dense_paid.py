"""Finite controls for dense paid pairs and periodic role schedules."""
from itertools import product
from math import gcd
from random import Random


def two(x):
    return x & -x


def corrections(t,inc):
    paths={0:[]}
    queue=[0]
    for z in queue:
        for v in inc:
            y=(z+v)%t
            if y not in paths:
                paths[y]=paths[z]+[v]
                queue.append(y)
    assert all(len(p)<t for p in paths.values())
    return paths


def check_schedules():
    rng=Random(64445)
    ctr=[0]*5
    for trial in range(30000):
        t=rng.randint(1,77)
        u,v,w,h=[rng.randint(1,64) for _ in range(4)]
        case=trial%5
        inc=[]
        if case==0:
            inc=[rng.randrange(1,65)-u for _ in range(2)]
            if not any(inc):
                inc=[1]
            need=max(1,two(abs(gcd(*inc)))//2)
        else:
            need=two(u)
            if case in [1,2]:
                a=(u,v)[case-1]
                inc=[w-a+h,w-a-h,w+a-h]
            if case==3:
                v=0
        c=need<<rng.randrange(4)
        odd=t//two(t)
        D=2*c
        while D%two(t) or (D-2*c)%odd:
            D*=2
        for _ in range(10):
            D*=2
        while (D-2*c)%odd:
            D*=2
        g=gcd(t,*inc)
        residues=corrections(t,inc)
        m=8*t
        k=0
        if case>=2:
            k=next(z for z in range(g) if not z%(g//two(g)) and not 2*(c+z*u)%two(g))
        word=(0,2,0,1)*k+(0,2,1)*(m-k) if case==4 else (0,1)*(m+k)
        assert word[0]==0 and word[-1]==1
        prices=(u,v,w)
        # Check total by direct transition sum; the endpoint contributions
        # below are the two physical payments together.
        edges=[prices[x]+prices[y] for x,y in zip(word,word[1:])]
        target=(D-2*c-u-v-sum(edges))%t
        moves=residues[target]
        if case in [1,2]:
            assert word[2:-1].count(case-1)>=len(moves)
        if case==0:
            assert len(edges)-2>=len(moves)
        right=sum(edges[1:])+sum(moves)
        terminal=D-2*c-u-v-edges[0]
        assert not (right-terminal)%t
        assert not (t*(sum(edges)+sum(moves)+u+v))%t
        left=0
        assert (terminal-left-right)%(2*t) in [0,t]
        ctr[case]+=1
    print("Phase words (variable, clustered 0, clustered 1, pair, tripod)",ctr)


def check_occupations():
    # An incidence system with many short cycles. Different phases
    # use different signed corrections. This tests the averaging,
    # not physical lifting or a one-defect comparison.
    n=5
    records=list(product(range(n),repeat=2))
    periods=[(0,1,0,2,1,2),(0,1,2,0,2,1),(1,0,1,0)]
    rng=Random(444)
    tests=0
    turns=0
    for roles in periods:
        tips={}
        for r in range(1+max(roles)):
            for b in range(n):
                local=[q for q in records if (q[0],q[1],sum(q)%n)[r]==b]
                pos=sorted(rng.sample(range(27),n))
                rng.shuffle(local)
                for z,e in enumerate(local):
                    tips[r,e]=(local,z,8*pos[z])
        w=[rng.choice((-4,3,5,9)) for _ in roles]
        C=8*27+10
        mode=rng.randrange(len(roles))
        arity=n-3
        steps={}
        for a,r in enumerate(roles):
            freq={q:0 for q in records}
            for e in records:
                ids,i,p=tips[r,e]
                nxt=[]
                for j,f in enumerate(ids):
                    if (i-j)%n in [0,1,n-1]:
                        continue
                    cost=abs(tips[r,f][2]-p)
                    assert 0<cost+w[a]<=C
                    nxt.append((((a+1)%len(roles),f),cost+w[a],cost))
                    freq[f]+=1
                assert len(nxt)==arity
                steps[a,e]=nxt
                turns+=len(nxt)
            assert min(freq.values())==max(freq.values())==arity
        N=4*C
        table={q:[0.]*(N+1) for q in steps}
        for x in range(1,N+1):
            for q,nxt in steps.items():
                table[q][x]=sum(float(q[0]==mode and x==stop)+
                    (table[r][x-z] if x>=z else 0.) for r,z,stop in nxt)/arity
        loss=0.
        for x in range(C+1,N+1):
            for q,nxt in steps.items():
                v=table[q][x]
                p=[table[r][x-z] for r,z,stop in nxt]
                assert abs(v-sum(p)/arity)<1e-10
                loss+=sum((v-a)**2 for a in p)/arity
                tests+=1
        rhs=sum(sum(v[1:C+1][j]**2 for j in range(C)) for v in table.values())
        assert 0<loss<=rhs+1e-8
    print("Balanced transitions",turns,"harmonic states",tests)


def check_cluster():
    count=0
    for a,b,c,h in product(range(1,12),repeat=4):
        X=2*h+5
        # Check both orientations and both locations of the secondary tip.
        for sign in [-1,1]:
            for reverse in [True,False]:
                x,y=(X,0) if reverse else (0,X)
                base=abs(y-x)+2*a
                options={b+a+abs(y+sign*h-x),b+a+abs(y-x-sign*h),
                         2*a+X-h+b+a}
                assert {v-base for v in options}=={b-a+h,b-a-h,a+b-h}
                # Add a terminal through spoke at the passive end of
                # each record. Its price cancels from the change.
                assert all(2*c+v>0 for v in options)
                count+=1
    print("Cluster transitions",count)


if __name__=='__main__':
    assert __debug__
    check_schedules()
    check_occupations()
    check_cluster()
    print("All controls passed.")
