"""Arithmetic controls on thin and repeated weighted links. Standard Python 3."""
from itertools import product
from math import gcd,ceil,log2
from random import Random

rng=Random(10829)

def power(x):
    return x>0 and x&(x-1)==0

def correction(modulus, h, count, limit, fixed=None):
    # Generate changing sets whose reduced residues generate every time.
    table={0:0}
    for _ in range(count):
        choices={0,h*rng.randrange(1,limit//h+1)}
        if fixed is not None:
            choices.add(fixed)
        while gcd(*choices)!=h:
            choices.add(h*rng.randrange(1,limit//h+1))
        prev=len(table)
        table={(old+v)%modulus:old+v for old,v in table.items() for v in choices}
        assert len(table)>=min(prev+1,modulus//gcd(modulus,h))
    assert set(table)==set(range(0,modulus,gcd(modulus,h)))
    return table

def sparse():
    samples=0
    for B in range(4,16):
        for a,h in product(range(1,3*B+1),range(1,2*B+1)):
            if not power(gcd(a,h)):
                continue
            K=10**rng.randint(1,6)
            R=ceil(256*B*B*log2(2+K))
            D=1<<((a*R-1).bit_length())
            r=2*((D-4*B*B)//(2*a))
            while (D-r*a)%h: r-=2
            e=D-r*a
            assert power(D) and R//2<=r<=2*R and 4*B*B<=e<=16*B*B
            for b in range(h,2*B+1,h):
                n=b//h-1
                bound=ceil(16*B*B/b)
                assert n+bound<=r
                table=correction(b,h,n,2*B,b)
                correction_price=table[e%b]
                assert correction_price<=4*B*B
                copies=(e-correction_price)//b
                assert 0<=copies<=bound and r*a+correction_price+copies*b==D
                samples+=1
    print("common increments with independently varying other entries",samples)

def thick():
    # Use smaller examples satisfying the actual inequalities on quartets
    # and the connector reserve, without the asymptotic sufficient test.
    samples=0
    for p in (1,2,3,7,10,12,15):
        for h in (0,1,2,3,4,5,6,7):
            if not power(gcd(p,h)):continue
            for rep in range(4):
                v=1500
                coords=[0]
                for j in range(8*v-1):
                    coords.append(coords[-1]+(h or 1)*rng.randint(1,2))
                groups=[]
                for i in range(v):
                    l,x=coords[2*i:2*i+2]
                    y,r=coords[2*v+2*i:2*v+2*i+2]
                    groups.append([l,x,y,r])
                extras=coords[4*v:]
                # Extend the monotone reserve for large h so it absorbs all
                # individual price jumps prior to any further arithmetic.
                step=h or 1
                largest=max(w[2]-w[1] for w in groups)
                while largest>len(extras)-2:
                    extras.append(extras[-1]+step)
                B=p*extras[-1]+1
                def visit(take,insert):
                    route=[]
                    for i,row in enumerate(groups):
                        l,x,y,r=row
                        row=[l,y,x,r] if i in take else row
                        route.extend(row if i%2==0 else row[::-1])
                    route+=extras[:insert+1]+[extras[-1]]
                    assert len(route)==len(set(route))
                    pairs=list(zip(route,route[1:]+route[:1]))
                    return p*sum(abs(i-j)+2 for i,j in pairs),set(pairs)
                base,pairs=visit(set(),0)
                assert base%(2*p)==0
                ds=[y-x for l,x,y,r in groups]
                assert base+8*p*B<2*p*sum(ds)
                D=1<<(base+4*p*B).bit_length()
                assert base+4*p*B<D<=base+2*p*sum(ds)
                if h:
                    tab=correction(2*p,h,2*p,128)
                    cost=tab[(D-base)%(2*p)]
                else:
                    cost=0
                assert (D-base-cost)%(2*p)==0
                target=(D-base-cost)//(2*p)
                changed=set()
                for i,gap in enumerate(ds):
                    if gap<=target:
                        target-=gap
                        changed.add(i)
                assert 0<=target<=len(extras)-2
                price,actual=visit(changed,target)
                assert price+cost==D
                for i in range(2*p):
                    a=groups[i][3 if i%2==0 else 0]
                    b=groups[i+1][3 if i%2==0 else 0]
                    assert (a,b) in actual & pairs
                samples+=1
    print("cyclic quartet layouts including fixed connector correction",samples)

def limiting():
    for q in (3,5,7,9):
        for k in range(1,40):
            assert (1<<k)%q
    print("uniform odd subdivisions retain the common divisor obstruction")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    sparse();thick();limiting()
