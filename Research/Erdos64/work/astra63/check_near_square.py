"""Finite controls for the near-square signed deletion route.
Python 3 standard library. Synthetic placements are not graph-minimum
tests or an implementation of the external dense multiset theorem.
"""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random

rng=Random(641745)
count=Counter()

def install():
    for _ in range(3000):
        m=rng.randint(12,80)
        spans=set(tuple(sorted(rng.sample(range(m),2))) for _ in range(35))
        def hull(rows):
            return {j for x,z in rows for j in range(x,z)}
        old=hull(spans)
        for w in sorted(spans):
            if hull(spans-{w})==old:spans.remove(w)
        P=sorted(spans)
        assert all(u<v for (_,u),(_,v) in zip(P,P[1:]))
        assert all(u<v for (_,u),(v,_) in zip(P,P[2:]))
        visited=[]
        last=0
        overlap=0
        price=m-1
        for j,(x,z) in enumerate(P):
            if x<last:
                overlap+=last-x
                count['reversed weak overlaps']+=1
            axis=list(range(last,x+1)) if x>=last else list(range(last,x-1,-1))
            visited.extend(axis)
            w=rng.randint(2,z-x+1)
            visited.extend([(j,v) for v in range(w-1)])
            last=z
            price+=w-(z-x)
        visited.extend(range(last,m))
        assert len(visited)==len(set(visited))
        assert len(visited)-1==price+2*overlap
        count['installed interval covers']+=1

def signed_positions():
    for _ in range(20000):
        a,u,x=sorted(rng.sample(range(1,150),3))
        p=rng.choice([1,2,4,8,16])
        i,j=rng.randint(1,20),rng.randint(1,20)
        assert (u-a-p-i)+(x-a-p-j)-(x-u-i-j)==2*(u-a)-2*p
        l,z,w,b=sorted(rng.sample(range(1,500),4))
        t,r=rng.randint(1,40),rng.randint(1,40)
        assert (w-l-t)+(b-z-r)-(z-l+b-w-t-r)==2*(w-z)
        count['stale contacts and scans']+=1

def wired():
    for trial in range(450):
        s=200
        x=sorted(rng.sample(range(20,75),13))
        z=sorted(rng.sample(range(135,190),13),reverse=True)
        p=[rng.randint(9,18) for i in x]
        S=[b-a-d for a,b,d in zip(x,z,p)]
        def gain(i,j):
            return p[i]+p[j]+z[i]-z[j]+x[i]-x[j]
        for i,j,h in ((0,1,2),(3,4,5)):
            assert gain(i,j)+gain(j,h)-gain(i,h)==2*p[j]
        for i in range(2,9):
            for j in range(i+1,10):
                assert -S[j]-gain(i,j)==S[i]-2*z[i]+2*x[j]
        def rung(i,forward):
            t=[x[i]]+[('r',i,k) for k in range(p[i]-1)]+[z[i]]
            return t if forward else t[::-1]
        j=11
        t=rng.randrange(1,p[j])
        armcost=rng.choice([1,2,4,8,16])
        arm=[('a',i) for i in range(armcost)]
        for a,b,c in product(range(2),range(2),range(4)):
            sel=[]
            if a:sel.append((0,1))
            if b:sel.append((3,5))
            if c:sel.append((6,6+c))
            last=0
            prefix=[]
            for i,k in sel:
                prefix.extend(range(last,x[i]))
                prefix.extend(rung(i,True))
                prefix.extend(range(z[i]-1,z[k],-1))
                prefix.extend(rung(k,False))
                last=x[k]+1
            prefix.extend(range(last,x[j]))
            prefix.extend(rung(j,True)[:t+1])
            prefix.extend(arm)
            assert len(prefix)==len(set(prefix))
            assert len(prefix)-1==x[j]+t+armcost+sum(gain(*w) for w in sel)
            count['ordered entry traversals']+=1
        bprime=s-S[j]
        left=x[j]+t+armcost
        right=s-z[j]+p[j]-t+armcost
        assert left+right==bprime+2*armcost


def sumset(Y,X):
    return {x+y for y in Y for x in X}

def triangle():
    for _ in range(12500):
        d=rng.randrange(1,22)
        U=set(rng.choices(range(-12,25),k=rng.randrange(1,12)))
        Y=set(rng.choices(range(-120,100),k=rng.randrange(1,31)))
        X=set(rng.choices(range(-50,1),k=rng.randrange(1,10)))
        left=sumset(Y,X)
        r={(x-u)%d for x in X for u in U}
        s={(y+u)%d for y in Y for u in U}
        assert len(left)*len(s)>=len(Y)*len(r)
        if 2*len(s)<len(r):
            assert len(left)>2*len(Y)
            count['helper doublings']+=1
        count['integer modular inequalities']+=1

def positive():
    # Use abstract progression only after it has already been supplied.
    for _ in range(500):
        d=rng.randrange(1,26)
        g=rng.randrange(1,12)
        large={0}
        for r in range(8):
            U={0,rng.randrange(1,8)}
            Y={0,-rng.randrange(1,8)}
            large=sumset(large,sumset(U,Y))
        residues={u%d for u in large}
        e=next(i for i in range(1,d+1) if {(j+i)%d for j in residues}==residues)
        assert d%e==0 and set(range(0,d,e))<=residues
        grid=set(range(0,1400,d))
        actual=sumset(grid,large)
        assert set(range(100*e,1200,e))<=actual
        lo,hi=((60+e-1)//e)*e,(1280//e)*e
        assert set(range(lo,hi+1,e))<=actual
        changes=rng.choices(range(1,25),k=75)
        old=sum(changes)
        dropped=[]
        while len(changes)>=e:
            res={0:0}
            a=0
            for j,val in enumerate(changes[:e],1):
                a=(a+val)%e
                if a in res:
                    i=res[a]
                    break
                res[a]=j
            u=sum(changes[i:j])
            del changes[i:j]
            assert u%e==0 and u<=hi-lo
            dropped.append(u)
            actual |= {x-u for x in actual}
            lo-=u
        assert sum(dropped)>=old-e*24
        assert set(range(lo,hi+1,e))<=actual
        full=[{0,-g*rng.randint(1,5),-g} for i in range(e)]
        # Verify all choices of helper residues by literal sums.
        for X in full:actual=sumset(actual,X)
        assert all(x in actual for x in range(lo,hi-e*g*5+1) if x%g==0)
        count['lifted positive grids']+=1


def spacing():
    for _ in range(10000):
        j=rng.choice([9,10,11,12,13])
        K=1<<j
        t=rng.randint(1,200)
        p=K*t//4
        u=rng.randrange(K//4)
        x=u*t+rng.randrange(t)
        y=(u+K//4+2)*t+rng.randrange(t)
        assert p+t<=y-x<=p+3*t
        count['eligible child offsets']+=1

if __name__=='__main__':
    install()
    signed_positions()
    wired()
    triangle()
    positive()
    spacing()
    for k,v in sorted(count.items()):print(f'{k} = {v}')
    print('Strong matching, end-access geometry and grid join checks passed.')
