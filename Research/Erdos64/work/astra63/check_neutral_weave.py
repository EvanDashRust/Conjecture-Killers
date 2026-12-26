"""Local checks for neutral_weave.md and the last two-exit case."""
from itertools import combinations, product
from random import Random
from sys import version_info

rng=Random(640195)


def materialize(x,y,prices,chosen):
    # Make an actual path with fresh labelled sites for each rung.
    chain=[0]
    for k,j in enumerate(chosen):
        a,b=(x[j],y[j]) if not k%2 else (y[j],x[j])
        assert (chain[-1]<a) if not k%2 else (chain[-1]>a)
        step=1 if not k%2 else -1
        chain.extend(range(chain[-1]+step,a+step,step))
        chain.extend((j,i) for i in range(1,prices[j]))
        chain.append(b)
    chain.extend(range(chain[-1]+1,x[-1]+2))
    assert len(set(chain))==len(chain)
    return len(chain)-1


def gains(x,y,prices,chosen):
    assert len(chosen)%2==0
    s=[v+u for u,v in zip(x,y)]
    return sum(prices[i]+s[i]+prices[j]-s[j] for i,j in zip(chosen[::2],chosen[1::2]))


def routes():
    checks=0
    for n in range(2,10):
        for _ in range(35):
            x=sorted(rng.sample(range(1,18),n))
            y=sorted(rng.sample(range(50,72),n),reverse=True)
            t=rng.randrange(2)
            prices=[b-a-t-2*rng.randrange(4) for a,b in zip(x,y)]
            for size in range(0,n+1,2):
                for chosen in combinations(range(n),size):
                    value=materialize(x,y,prices,chosen)
                    h=gains(x,y,prices,chosen)
                    err=[y[r]-x[r]-prices[r] for r in range(n)]
                    mixed=sum(2*(y[i]-x[j])-err[i]-err[j]
                              for i,j in zip(chosen[::2],chosen[1::2]))
                    assert value==h+x[-1]+1 and not h%2 and mixed==h
                    checks+=1
    print("literal alternating routes",checks)


def sliding():
    trials=moves=nonmonotone=0
    for v in range(4,24):
        for _ in range(140):
            s=[rng.randrange(2000,4000)]
            for j in range(4*v-1):
                s.append(s[-1]-rng.randrange(2,6))
            e=[rng.randrange(1+v//3)*2 for _ in s]
            u=[2*i for i in range(len(s))]
            h=[2*(s[i]+u[i]-u[i+1])-e[i]-e[i+1] for i in range(0,len(s),2)]
            jump=max(abs(a-b) for a,b in zip(h,h[1:]))
            assert sum(h[:v])-sum(h[v:])>=v*v
            rank=list(range(v,2*v))
            def cost():return sum(h[i] for i in rank)
            values=[cost()]
            for i in range(v):
                while rank[i]>i:
                    rank[i]-=1
                    assert len(set(rank))==v
                    values.append(cost())
                    assert abs(values[-1]-values[-2])<=jump
                    moves+=1
            assert rank==list(range(v))
            nonmonotone+=int(any(x>y for x,y in zip(values,values[1:])))
            # Exact union of the moving even grids as a bit set.
            cover=sum(1<<i for i in range(0,jump+1,2))
            seen=0
            minimum=min(values)
            for x in values:
                seen |= cover << (x-minimum)
            top=max(values)-minimum+jump
            assert seen==((1<<(top+2))-1)//3
            trials+=1
    print("sliding lists",trials,"moves",moves,"nonmonotone histories",nonmonotone)


def end_pairs():
    checks=0
    for parity in [0,1]:
        for _ in range(8000):
            base=rng.randint(1,1000)
            Q=1<<(8*base).bit_length()
            x,y=sorted(rng.sample(range(base+1),2))
            e=[rng.randrange(base+1) for _ in range(2)]
            t=[rng.randint(5*base,7*base) for _ in range(2)]
            for j,a in enumerate((x,y)):t[j]+=(parity+e[j]-a-t[j])%2
            required=sum(t)-sum(e)
            assert (required-(y-x))%2==0 and base<=required<=16*base
            assert sum(Q-t[i]+e[i] for i in (0,1))+required==2*Q
            checks+=1
    print("same-power end pairs",checks)


def dispersion():
    tests=0
    for u in range(600,1601,10):
        for _ in range(30):
            s=[3000000]
            for i in range(399):
                s.append(s[-1]-rng.randint(2,12)-rng.choice([0]*9+[u]))
            h=[2*v-2*rng.randint(0,u//80) for v in s]
            jumps=[j for j in range(len(h)-1) if abs(h[j]-h[j+1])*10>u]
            assert all((s[j]-s[j+1])*30>=u for j in jumps)
            assert len(jumps)*u<=30*(s[0]-s[-1])
            tests+=1
    print("gap splitting controls",tests)


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    routes()
    sliding()
    end_pairs()
    dispersion()
    print("PASS. Finite arithmetic and routing checks only.")
