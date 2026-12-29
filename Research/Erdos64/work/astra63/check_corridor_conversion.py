"""Finite checks for corridor_conversion.md, independent of availability hypotheses."""
from itertools import permutations
from random import Random
from collections import Counter
rng=Random(639)
stats=Counter()

def cost(order,q,start=0):
    n=len(q)-1
    route=[0]+list(order)+[n]
    return sum(abs(q[i][(k+start)%2]-q[j][(k+start)%2]) for k,(i,j) in enumerate(zip(route,route[1:])))+sum(q[i][2] for i in order)

def uncross(order,q,start):
    order=list(order)
    while True:
        cut=next((j for j in range(len(order)-1) if order[j]>order[j+1]),None)
        if cut is None:return order
        if cut and order[cut-1]>order[cut+1]:
            cut-=1
            stats['earlier removal']+=1
        else:stats['later removal']+=1
        new=order[:cut]+order[cut+2:]
        assert cost(new,q,start)<=cost(order,q,start)
        order=new

for k in range(2,8):
    for shape in range(2):
        a,b=10,10
        q=[]
        for i in range(k):
            if i%2 or shape:
                a+=rng.randrange(10,50);b+=rng.randrange(10,50)
            q.append((a+rng.randrange(-1,2),b+rng.randrange(-1,2),8))
        q.sort(key=lambda v:v[0]+v[1])
        original=[(0,0,0)]+q+[(a+20,b+20,0)]
        adjusted=[(0,0,0)]
        for u,v,h in original[1:]:
            x,y,c=adjusted[-1]
            X,Y=max(x,u-h),max(y,v-h)
            assert abs(X-u)<=h and abs(Y-v)<=h
            adjusted.append((X,Y,h))
        for order in permutations(range(1,k+1)):
            for start in (0,1):
                sorted_order=uncross(order,adjusted,start)
                assert sorted_order==sorted(sorted_order)
                assert len(sorted_order)%2==k%2
                assert cost(order,adjusted,start)<=cost(order,original,start)+2*sum(t[2] for t in q)
                stats['orders']+=1

# Trial intervals alternate between rails. Their paid displacements and
# landing errors vary by many orders of magnitude.
for rep in range(3000):
    delta=1/32
    k=rng.randrange(2,40)
    starts=[0,0]
    layers=[]
    for i in range(k):
        j=i%2
        length=32*10**rng.randrange(1,12)
        s=rng.randrange(0,length//128+1)
        l,r=starts[j],starts[j]+length
        starts[j]=r
        starts[1-j]+=rng.randrange(s+1)
        v=starts[1-j]
        x=r-rng.randint(int(2*delta*length),int(3*delta*length))
        y=max(0,v+rng.randint(-s,s))
        layers.append((j,l,r,s,v,x,y))
    keep=[]
    for i,(j,l,r,s,v,x,y) in enumerate(layers):
        left=l+delta*(r-l);right=r-delta*(r-l)
        if any(a!=j and w+h>=left and w-h<=right for a,_,_,h,w,_,_ in layers):
            stats['discarded bands']+=1
            continue
        keep.append(i)
    lost=sum(r-l for i,(j,l,r,s,v,x,y) in enumerate(layers) if i not in keep)
    assert lost<=2*(1+1/delta)*sum(v[3] for v in layers)
    last=[-1,-1]
    covered=0
    active=None
    for h,i in enumerate(keep):
        j,l,r,s,v,x,y=layers[i]
        assert active in (None,j)
        if active is None:last[j]=0
        assert last[j]<=l+delta*(r-l)
        assert x>=r-3*delta*(r-l)
        covered+=x-last[j]
        last[j]=x
        next_rail=layers[keep[h+1]][0] if h+1<len(keep) else j
        if next_rail!=j:
            y=min(y,starts[next_rail])
            assert last[next_rail]<y
            last[next_rail]=y
            stats['switches']+=1
        active=next_rail
    assert covered>=(1-4*delta)*sum(layers[i][2]-layers[i][1] for i in keep)
    stats['filter instances']+=1
for k,v in sorted(stats.items()):print(k,v)
