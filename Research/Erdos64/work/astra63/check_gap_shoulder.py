"""Finite checks for gap_shoulder.md. Integer coordinates scaled by a divisor."""
from itertools import combinations,product

def surgery(m,sites,route):
    # Consecutive groups consist of two sites. Keep edges between groups.
    path=list(range(sites[0]+1))
    jumps=[]
    for k,(i,j) in enumerate(zip(route,route[1:])):
        u,v=sites[i],sites[j]
        assert path[-1]==u
        if k%2==0:
            jumps.append((i,j))
            path.append(v)
        else:
            assert min(i,j)%2==1 and abs(i-j)==1
            step=1 if u<v else -1
            path.extend(range(u+step,v+step,step))
    path.extend(range(sites[-1]+1,m+1))
    assert path[0]==0 and path[-1]==m and len(path)==len(set(path))
    skipped=sum(sites[i+1]-sites[i] for i in range(0,len(sites),2))
    assert m+1-len(path)==skipped-len(jumps)
    return {tuple(sorted(pair)) for pair in jumps}

n=16
orders=[
    ([0,3,4,1,2,5],{(0,3),(1,4),(2,5)}),
    ([0,3,4,2,1,5],{(0,3),(1,5),(2,4)}),
    ([0,2,1,4,3,5],{(0,2),(1,4),(3,5)}),
    ([0,5,6,3,4,1,2,7],{(0,5),(1,4),(2,7),(3,6)}),
]
count=0
for order,edges in orders:
    for sites in combinations(range(n+1),len(order)):
        assert surgery(n,sites,order)==edges
        count+=1
print("physical order surgeries =",count)

def between(q,maxval):
    return 0<q<maxval

g=32
strict=touch=0
for a,b in product(range(1,g),repeat=2):
    if a+b<g:continue
    trials=[(xi,g+a+b-xi) for xi in range(g,2*g-b+1)]
    if a+b==g:trials.append((g+a,g+b))
    for xi,w in trials:
        if not g<=w<=2*g-a:continue
        V,T=3*g-w,3*g-b
        if xi<V:
            start=xi+g-b
            assert start==V-g+a and xi<start<V
            eps=min(g-a,g-b,V-g,start-a)/8
            x=a+eps
            for i in (1,2,3):
                u=i*eps/8
                t=start+u
                for wx,wt in product([0,x+b-g],[0,u]):
                    assert a<x<t<V<min(3*g-wx,3*g-wt)
                    assert between(eps,g) and between(V-t,g) and between(t-x,g)
                    assert between(eps+V-t+abs(wx-wt),g)
                    assert xi<t<T<3*g and t-xi+3*g-T==g+u
                    strict+=1
        elif xi==V:
            assert a+b==g and xi==g+a and w==g+b
            eps=min(a,b)/8
            t=V-eps
            for i in (1,2,3):
                u=i*eps/4
                x=a+u
                for wx,wt in product([0,u],[0,b]):
                    assert a<x<t<V<min(3*g-wx,3*g-wt)
                    assert between(u,g) and between(V-t,g) and between(t-x,g)
                    assert between(u+eps+abs(wx-wt),g)
                    assert 0<x<T<3*g and x+3*g-T==g+u
                    touch+=1
assert strict and touch
print("strict and touching cases =",strict,touch)

inward=central=0
for t in range(g+1,2*g):
    for x,w in product(range(1,g+1),repeat=2):
        if x+3*g-w-t<g or t-x+w<g:continue
        assert t-2*g<=x-w<=t-g
        if x+w>=g:
            assert 2*x>=t-g and 2*w>=2*g-t
        inward+=1
for x0 in range(1,g):
    eps=x0/8
    for u in [eps/8,eps/2,eps*.75]:
        assert between(g+eps-x0,g)
        assert between(g-u-eps,g)
        assert between(g+2*eps-x0+u,g)
        central+=1
print("inward and central inequalities =",inward,central)
