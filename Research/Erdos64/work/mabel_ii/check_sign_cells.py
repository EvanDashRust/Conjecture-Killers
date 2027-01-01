"""Finite controls for three_rich_menus. The very large simultaneous list
uses a probability proof. Here sample the exact local operations and test
the probability bounds with integers.
"""
from collections import Counter
from itertools import product,combinations
from math import gcd
from random import Random

from sign_cells import WORD, check_word, refine

rng=Random(865123739)
N=Counter()
K=1<<36
period=64*K
F,G,smallest=check_word()


def bounds():
    assert 10**6*2**17>64**6
    assert (period**6+4*period**2).bit_length()<K//(256*(1<<17))
    assert (K-90)//72>=K//256
    slopes=[1,-1,2,-2,-3,3]
    assert sum(gcd(x-y,K) for x,y in combinations(slopes,2))<=90
    assert 6*sum(gcd(x,K) for x in slopes)<=72
    for i,(p,c) in enumerate(WORD):
        for j,(q,d) in enumerate(WORD):
            for e in range(15):
                power=1<<e
                if c==d and power>p+q:
                    assert (i+power-p-q)%64!=j
                    N["small power checks"]+=1
    for u,v,d in product(range(2),range(2),range(64)):
        yes=sum(i in F[u] and (i+d)%64 in G[v] for i in range(64))
        contrary=sum(i in G[u] and (i+d)%64 in F[v] for i in range(64))
        assert yes==contrary
        if d or u!=v:
            assert yes>=8
            N["two-sign directions"]+=1


def direct_pairs():
    for k in (1,2,4,8,16):
        table,f,g=refine([rng.randrange(64) for _ in range(k)])
        length=len(table)
        assert len(f[0]&f[1])==10*k and len(g[0]&g[1])==10*k
        # One explicit traversal along the list with prices at fixed offsets.
        L=1<<18
        d=[0]
        for i in range(1,length):
            d.append(d[-1]+int(table[i][1]!=table[i-1][1]))
        startflip=table[0][1]
        x=[i*L+L//2+5*d[i]+startflip for i in range(length)]
        assert all(x[i]%2==table[i][1] for i in range(length))
        for _ in range(16000):
            i,j=sorted(rng.sample(range(length),2))
            a=L*table[i][0]+rng.choice([0,2])
            b=L*table[j][0]+rng.choice([0,2])
            l=rng.randrange(2*(d[j]-d[i])+1)
            cost=x[j]-x[i]+a+b-2*l
            assert cost&(cost-1)
            N["actual fixed sums"]+=1


def six_and_two():
    # Build a single lazy partial rotation table satisfying many sampled
    # requests at once. New requests use residues disjoint from earlier ones.
    fixed={}
    def bit(x,c,mask):
        return (x//K+fixed[x%K])%64 in mask[c]
    def bind(req):
        groups={}
        for x,c,mask in req:
            s=x%K
            if s in fixed:
                return False
            permitted={i for i in range(64) if (x//K+i)%64 in mask[c]}
            groups[s]=groups.get(s,set(range(64)))&permitted
            if not groups[s]:
                return False
        for s,v in groups.items():
            fixed[s]=rng.choice(sorted(v))
        return True
    L=1<<20
    for _ in range(4000):
        cells=[rng.randrange(-period,period) for _ in range(6)]
        j=0
        while True:
            z=rng.randrange(K)
            terms=[(v+a*z,e,F if i%2==0 else G) for i,(a,v) in
                   enumerate(zip([1,-1,2,-2,-3,3],cells)) for e in [0,1]]
            if bind(terms):
                break
            j+=1
            assert j<50
        assert all(bit(*term) for term in terms)
        costs=[rng.randint(9,12)*L*period+rng.randrange(L) for _ in range(3)]
        actual=[a+u*z*L for a,u in zip(costs,[1,2,-3])]
        assert all(x>period*L for x in actual)
        assert sum(costs)==sum(actual)
        N["six positions"]+=1
    for mode in range(3):
        for _ in range(1200):
            i=rng.randrange(period)
            j=(i if mode==0 else (i+K*rng.randint(1,63))%period
               if mode==1 else (i+rng.randrange(1,K))%period)
            e=rng.randrange(2)
            f=1-e if mode==0 else rng.randrange(2)
            for _ in range(50):
                z=rng.randrange(K)
                ls=[(i+z,e,F),(j+z,f,G),(i-z,e,G),(j-z,f,F)]
                if bind(ls):
                    break
            else:
                raise AssertionError
            assert all(bit(*v) for v in ls)
            shift=rng.randrange(-200,201)*2
            for d in [1,2,3,4]:
                a=(2*period+z)*L+shift
                b=(2*period-z)*L+d-shift
                assert (a+b-d)&(a+b-d-1)==0
                N["reverse arithmetic"]+=1
    N["simultaneous rotation entries"]=len(fixed)


def checksum():
    # Small versions of the carry and offset tests.
    for m in range(7,34):
        T=1<<(m**3-1).bit_length()
        for k in range(m):
            for a,b in product(range(1,m+1),repeat=2):
                r=(6*m+1)*k+a+b
                if r%2==0:
                    assert 1<=r//2-3*m*k<=r//2<=4*m*m<6*m*m<T
                    N["all reduction intervals"]+=1
    for _ in range(22000):
        d=501
        bits=[10,18,26,34,42,50,58]
        # All possible label differences are even before reduction.
        labels=[2*j for j in range(18)]
        E={(a-b)%d for a in labels for b in labels}
        tags=rng.sample(sorted(set(range(d))-E),len(bits))
        idx=rng.randrange(len(bits))
        b=bits[idx]
        q=1<<b
        y=(rng.getrandbits(65)|q)&~(2*q)
        y=(y&~255)+rng.randint(100,255)
        if any((y>>(j+1))%128==127 for j in bits[:-1]):
            continue
        value=lambda x:sum(t*((x>>u)&1) for u,t in zip(bits,tags))%d
        assert value(y+q)==value(y-q)==(value(y)-tags[idx])%d
        old=y-q
        u=rng.randint(1,100)
        p=1<<rng.randint(9,72)
        new=(old-u+p)%(1<<65)
        assert new%256!=old%256
        assert (value(new)-value(old))%d not in E-{0}
        N["signed and carried checks"]+=1


if __name__=="__main__":
    bounds()
    direct_pairs()
    six_and_two()
    checksum()
    for k,v in sorted(N.items()):
        print(k,v)
