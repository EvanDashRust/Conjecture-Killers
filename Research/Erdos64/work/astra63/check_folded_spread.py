"""Arithmetic and path tests for folded_spread.md, not proof by exhaustion."""
from fractions import Fraction
from itertools import product
from random import Random


def interior(path, count):
    vertices = [path[0]]+[("private",path[0],path[1],i)
                           for i in range(1,count)]+[path[1]]
    assert len(vertices)-1==count
    return vertices


def join(*paths):
    walk=[paths[0][0]]
    for path in paths:
        assert walk[-1]==path[0]
        walk.extend(path[1:])
    assert len(walk)==len(set(walk)),walk
    return walk


def packet(u,v,last,off=0):
    prices=[last]
    for i in (2,1,0):
        prices.insert(0,prices[0]+u[i]+v[i])
    L=[("left",off+i) for i in range(4)]
    R=[("right",off+i) for i in range(4)]
    across=[interior((L[i],R[i]),prices[i]) for i in range(3)]
    left=[interior((L[i],L[i+1]),u[i]) for i in range(3)]
    right=[interior((R[i],R[i+1]),v[i]) for i in range(3)]
    choices=[join(*left),
             join(across[0],right[0],across[1][::-1],*left[1:]),
             join(across[0],right[0],right[1],across[2][::-1],left[2])]
    assert all(q[0]==L[0] and q[-1]==L[3] and R[3] not in q for q in choices)
    w=prices[0]-u[0]
    assert [len(c)-len(choices[0]) for c in choices]==[0,2*w,2*(w-u[1])]
    return choices,prices[0]


def rail_control(rng):
    trials=chains=0
    for e in product(range(1,4),repeat=6):
        for length in (3,6,23,110):
            packet(e[:3],e[3:],length)
            trials+=1
    for _ in range(60):
        k=rng.randrange(1,6)
        p=18
        choices=[]
        for i in reversed(range(k)):
            u=[rng.randint(1,3),1,rng.randint(1,3)]
            v=[rng.randint(1,3) for _ in u]
            c,p=packet(u,v,p,3*i)
            choices.insert(0,c)
        for paths in product(*choices):
            join(*paths)
            chains+=1
    print("lead triples",trials,"independent packet routes",chains)


def pair_control(rng):
    tests=0
    for B in (64,80,100,128,180,256,320,384):
        r=int(3.8*B**(2/3))
        assert (r**3-3*r*B)>24*B**2
        for _ in range(20):
            W=rng.sample(range(B-3,2*B),r)
            bins={}
            for x in sorted(W):
                bins.setdefault(x//r,[]).append(x)
            pairs=[(vals[i],vals[-1-i]) for vals in bins.values()
                   for i in range(len(vals)//2)]
            width=sum(b-a for a,b in pairs)
            assert width>=2*B
            increments=[b-a for a,b in pairs]
            assert max(increments)<=r
            increments.extend(rng.sample(range(B-3,2*B),B//2))
            got=(1<<(r+1))-1
            upper=r
            for d in increments:
                got|=got<<d
                upper+=d
            assert got==(1<<(upper+1))-1
            tests+=1
    print("integer overlap tests",tests)


def scale_control(rng):
    scales=checks=0
    for i,v in product(range(20,62),(1,3,7,32,71,290,1000,10000,100000)):
        B=2**(3*i)
        k=256*4096*v*2**(2*i)
        if k>B:
            continue
        r=k//(4096*v)
        Q=k*B//(64*v)
        assert 6*B*r+5*B<=2*Q
        assert 16*v*Q<=k*B
        assert k*(B-1)>v*(Q+2)
        assert r**3-3*r*B>24*B**2
        assert (k-2*r)*(B-3)>=k*B//2
        assert (1+v*(Q+2))<=8*v*Q
        scales+=1
        for _ in range(200):
            D=1<<(rng.randrange(2*i,5*i+15)+4)
            a,b=(rng.randrange(B) for _ in range(2))
            f,g=sorted((rng.randrange(B),rng.randrange(B)))
            s,t=(rng.randint(Q,8*v*Q) for _ in range(2))
            c,d=D-s,D-t
            if min(c,d)<1 or (f+a+c-g-b-d)%2:
                continue
            need=s+t-a-b-(g-f)
            assert 6*B*r<=need<=k*B and need%2==0
            assert c+d+need+a+b+g-f==2*D
            checks+=1
    print("large exact thresholds",scales,"matched labels and phases",checks)


def expected_count():
    # Maximize E[#pure-3#good-2#runs] on successively deeper abstract chains.
    # Symbols G,B,P denote a good step, bad step, paid interruption.
    states={s:Fraction(0) for s in "GBP"}
    tests=0
    for _ in range(90):
        new={}
        for parent in "GBP":
            options=[]
            for pair in product("GBP",repeat=2):
                if parent=="B" and pair==("B","B"):
                    continue
                def score(s):
                    return (states[s]+int(s!="P")-3*int(s=="G")
                            -2*int(s!="P" and parent=="P"))
                options.append(sum(map(score,pair))/2)
                tests+=1
            new[parent]=max(options)
        states=new
        assert states["P"]<=0
    print("fair-choice local tests",tests)


if __name__=="__main__":
    rng=Random(202612300716)
    rail_control(rng)
    pair_control(rng)
    scale_control(rng)
    expected_count()
