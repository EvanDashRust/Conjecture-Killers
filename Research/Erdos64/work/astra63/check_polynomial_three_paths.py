"""Deterministic controls for polynomial_three_paths.md. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random
rng = Random(252114)
stat = Counter()
ABC = {0, 1, 2}
ALL = list(combinations(sorted(ABC),2))


def weighted_packets():
    for _ in range(4000):
        H = rng.randint(2,12)
        g = rng.choice([1,2,4])
        values = 1
        for j in range(2*H):
            while True:
                s = {rng.randrange(H+1) for _ in range(6)}
                if gcd(*(x-min(s) for x in s)) == 1:
                    break
            out = 0
            for v in s:
                out |= values << (v*g)
            values = out
        assert values & (values << g)
        stat["primitive_packets"] += 1
    for _ in range(500):
        R = rng.randint(2,4)
        H = R*R
        U = R**6
        L = 0
        pos, adjust = [], []
        steps = 10*U//R
        live = 0
        for i in range(steps):
            if not live:
                if i == 0 or adjust[-1]:
                    pos.append(L)
                adjust.append(len(adjust)%2==1)
                line = 0
            w = rng.randint(1,2*R)
            L += rng.randint(1,H) if not adjust[-1] and line<=2*H else w
            L += rng.randrange(R)
            line += 1
            live += w
            if live >= U:
                assert line >= 2*H+1
                live=0
        assert all(y-x>=U for x,y in zip(pos,pos[1:]))
        stat['positive_spacings'] += len(pos)-1


def append(P,Q):
    assert Q[0]==P[-1]
    return P+Q[1:]


def validate(D):
    flat=[v for p in D.values() for v in p]
    assert len(set(flat))==len(flat)
    stat['independent_pairs'] += 1

def lane_tests():
    # Five windows with two guards on either side. Closest portal
    # repetitions are handled separately by wait windows.
    for _ in range(900):
        lengths = [[rng.randint(2,8) for j in ABC] for i in range(5)]
        sta = [-1]*3
        L = []
        for t in lengths:
            for j in ABC:
                sta[j] += rng.randrange(3)
            L.append([[(j,k) for k in range(sta[j],sta[j]+a+1)] for j,a in enumerate(t)])
            sta=[sta[j]+t[j] for j in ABC]
        arms = []
        for i in range(5):
            graph = rng.sample(ALL,2)
            routes = []
            for u,v in graph:
                x,y = rng.randrange(1,lengths[i][u]),rng.randrange(1,lengths[i][v])
                routes.append((u,x,v,y,[(10+i,u,v)]))
            arms.append(routes)
        choice = [0,1,2] if rng.randrange(2) else [0,0,2]
        arms[2]=[]
        tips=[]
        for j in choice:
            q=rng.choice([x for x in range(lengths[2][j]+1) if (j,x) not in tips])
            tips.append((j,q))
        tree=[[(30,0)],[(30,1),(30,0)],[(30,2),(30,3),(30,0)]]
        for i,j in ALL:
            a,x=tips[i]
            b,y=tips[j]
            if a==b and x>y:
                a,b=b,a
                x,y=y,x
            route=tree[i][:-1]+list(reversed(tree[j]))
            if (x in (0,lengths[2][a])) or (y in (0,lengths[2][b])):
                stat['turns_at_portal'] += 1
            arms[2].append((a,x,b,y,route))

        def choices(i, missing):
            yield {j:L[i][j] for j in ABC-{missing}}
            for a,x,b,y,route in arms[i]:
                if a==b and a!=missing:
                    yield {j:(L[i][a][:x+1]+route+L[i][a][y:]
                              if j==a else L[i][j]) for j in ABC-{missing}}
                    continue
                if a==b or missing not in (a,b):
                    continue
                if missing==a:
                    a,b=b,a
                    x,y=y,x
                    route=list(reversed(route))
                c,=ABC-{a,b}
                yield {c:L[i][c],b:L[i][a][:x+1]+route+L[i][b][y:]}

        def join(G,T):
            result={}
            for j,p in T.items():
                a,k=p[0]
                c,h=G[a][-1]
                assert c==a and h<=k
                if k==h:
                    stat["same_portal"] += 1
                result[j]=append(G[a]+[(c,v) for v in range(h+1,k+1)],p)
            validate(result)
            return result

        def through(i, start):
            result={}
            for A in choices(i,start):
                for B in choices(i+1,next(iter(ABC-set(A)))):
                    R=join(A,B)
                    end,=ABC-set(R)
                    result[end]=R
            assert len(result)==3
            return result

        entrance,exit_ = rng.randrange(3),rng.randrange(3)
        left = through(0, entrance)
        right = {j:through(3,j)[exit_] for j in ABC}
        vals=set()
        for m in ABC:
            for C in choices(2,m):
                a,=ABC-set(C)
                P=join(join(left[m],C),right[a])
                vals.add(sum(len(v)-1 for v in P.values()))
        d=gcd(*(v-min(vals) for v in vals))
        assert d in (1,2,4)
        stat["gcd_"+str(d)]+=1

def cap_tests():
    for g in (1,2,4):
        for _ in range(200):
            S=0
            groups=[]
            for j in range(40):
                b=rng.randint(2,100)
                a=rng.randrange(1,51)*g//2+int(g==1)
                x=rng.randint(0,b)
                L,R=x+a,b-x+a
                phase=(S+L)%g
                for s,l,r,base,c,p in groups:
                    if p != phase:
                        continue
                    lo=S-s+r-base+L
                    assert lo%g==0 and lo>0
                    assert abs(lo-(S-s))<=5*100
                    stat['cap_phases'] += 1
                groups.append((S,L,R,b,a,phase))
                S+=b+rng.randint(6,200)
    for j in range(1,21):
        t=2**j
        D=1024*t
        for g in (1,2,4):
            for _ in range(200):
                v=rng.randrange(32*t,40*t)
                delta=rng.randint(-5*t,5*t)
                s2=2*D+rng.randint(-2*t,2*t)
                baseline=(s2-g*v)//2+delta
                if baseline%g==0:
                    assert baseline<=D<=baseline+g*v
                    stat['spacing_hits'] += 1


weighted_packets()
lane_tests()
cap_tests()
for name,value in sorted(stat.items()):
    print(name,value)
