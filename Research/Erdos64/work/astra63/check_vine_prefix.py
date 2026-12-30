"""Order tests for vine_prefix_prices.md. Python 3 only."""
from itertools import product
from random import Random

def initial_walk(n):
    # Two a--r rails. Rung i connects X_i to Y_i. P starts on X.
    a,r="a","r"
    x=[(0,i) for i in range(n)]
    y=[(1,i) for i in range(n)]
    edges={(a,x[0]),(a,y[0]),(x[-1],r),(y[-1],r)}
    edges.update(zip(x,x[1:]))
    edges.update(zip(y,y[1:]))
    edges.update(zip(x,y))
    p=[a]
    for i in range(n):
        p.extend((x[i],y[i]) if i%2==0 else (y[i],x[i]))
    p.append(r)
    return x,y,edges,p

def one(rng,n):
    x,y,edges,p=initial_walk(n)
    b=y[0]
    w={}
    for s,t in sorted(edges,key=str):
        z=(rng.randrange(1,50) if isinstance(s,tuple)
            and isinstance(t,tuple) and t[0]!=s[0] else rng.randrange(1,9))
        w[s,t]=w[t,s]=z
    def cost(q):
        assert len(q)==len(set(q))
        return sum(w[i,j] for i,j in zip(q,q[1:]))
    old=cost(p)
    u=[cost(["a"]+x[:i+1]) for i in range(n)]
    v=[cost(["a"]+y[:i+1]) for i in range(n)]
    offers={}
    for i in range(1,n):
        q=["a"]+x[:i+1]+y[:i+1][::-1]
        assert q[-1]==b
        offers[i]=cost(q)
        assert offers[i]==u[i]+v[i]+w[x[i],y[i]]-v[0]
    picked=0
    for start in (1,2):
        W,V=(u,v) if start%2==0 else (v,u)
        gains={}
        prev=-1
        for i in range(start,n-1,2):
            g=w[x[i],y[i]]+w[x[i+1],y[i+1]]+V[i+1]-V[i]-W[i+1]+W[i]
            val=offers[i]+offers[i+1]-g
            assert val==2*(W[i+1]+V[i]-v[0]) and val>prev
            prev=val
            if g>0:
                gains[i]=g
        subsets=set()
        for bits in product((0,1),repeat=len(gains)):
            remove=set();gain=0
            for i,bits_i in zip(gains,bits):
                if bits_i:
                    remove|={2*i+2,2*i+3}
                    gain+=gains[i]
            q=[a for j,a in enumerate(p) if j not in remove]
            assert old-cost(q)==gain
            subsets.add(gain)
            picked+=1
        cap=len({a+b for a in offers.values() for b in offers.values()})
        assert (len(subsets)-1)*cap*8>=len(gains)**2
    return picked

if __name__=='__main__':
    rng=Random(547)
    print('weighted replacement paths:',sum(one(rng, n) for n in range(4,17) for _ in range(120)))
