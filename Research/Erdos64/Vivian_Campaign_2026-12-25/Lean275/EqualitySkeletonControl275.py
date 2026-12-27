"""Independent small-component and equality skeleton control.
A free component gets one contact to each of two distinct low labels,
and one or two contacts to the hub x. All its own vertices must be full.
Count the original induced component plus actual hub star; reject C4.
No claim of global dyadic-freeness."""
from itertools import combinations,product
from random import Random

def c4free(g):
    return all((a&b).bit_count()<2 for i,a in enumerate(g) for b in g[i+1:])
def connected(g):
    if not g:return False
    a=1
    while True:
        old=a
        for i in range(len(g)):
            if a>>i&1:a|=g[i]
        if a==old:return a==(1<<len(g))-1
def enum_small(n,h):
    edges=list(combinations(range(n),2));cnt=0; tested=0
    types=set()
    for mask in range(1<<len(edges)):
        g=[0]*n
        for i,(a,b) in enumerate(edges):
            if mask>>i&1:g[a]|=1<<b;g[b]|=1<<a
        if not connected(g) or not c4free(g):continue
        for lo1,lo2 in product(range(n),repeat=2):
            for hub in combinations(range(n),h):
                tested+=1
                deg=[x.bit_count()+(i==lo1)+(i==lo2)+(i in hub) for i,x in enumerate(g)]
                if min(deg)<3:continue
                H=g.copy()+[0]
                for u in hub:H[u]|=1<<n;H[n]|=1<<u
                if not c4free(H):continue
                cnt+=1;types.add((sum(x.bit_count() for x in g)//2,tuple(sorted(deg)),lo1==lo2))
                if n==1:assert h==1 and lo1==lo2==hub[0]
                if n==2:assert h==2 and lo1!=lo2 and len(hub)==2
                if n==3:assert h==1 and sum(x.bit_count() for x in g)==6 and len({lo1,lo2,hub[0]})==3
                assert n<=3
    return tested,cnt,types
tot=0
for n in range(1,6):
    for h in (1,2):
        t,c,types=enum_small(n,h)
        tot+=t
        print("size",n,"hub_contacts",h,"tested",t,"legal",c,"types",sorted(types))
print("total_small_trials",tot)

# Cubic connector R: K4, prism6, cube, prism10. Build the odd-k
# sharp-count skeleton with two designated charged singleton edges,
# other edges substituted by singleton, paid-edge or triangle.
def connector(l):
    if l==4:return list(combinations(range(4),2))
    q=l//2
    return sorted({tuple(sorted((i,(i+1)%q))) for i in range(q)}|
                  {tuple(sorted((i+q,(i+1)%q+q))) for i in range(q)}|
                  {(i,i+q) for i in range(q)})

def graph(l,es,types,charged):
    x=l;D=set(range(l+1));g=[0]*(l+1);comps=[]
    def add(a,b):g[a]|=1<<b;g[b]|=1<<a
    for j,(u,v) in enumerate(es):
        p=len(g)
        if j in charged:
            g.append(0);add(u,p);add(v,p);comps.append([p]);continue
        t=types[j]
        if t==0:
            g.append(0);add(u,p);add(v,p);add(x,p);comps.append([p])
        elif t==1:
            g.extend([0,0]);add(p,p+1);add(u,p);add(v,p+1);add(x,p);add(x,p+1);comps.append([p,p+1])
        else:
            g.extend([0,0,0]);add(p,p+1);add(p+1,p+2);add(p+2,p);add(u,p);add(v,p+1);add(x,p+2);comps.append([p,p+1,p+2])
    return g,comps
rng=Random(275)
tested=sf=rankchecks=octagons=0
for l in (4,6,8,10,12):
    es=connector(l);assert len(es)==3*l//2
    for _ in range(1000):
        charged=set(rng.sample(range(len(es)),2))
        types=[rng.randrange(3) for q in es]
        g,cs=graph(l,es,types,charged);tested+=1
        if not c4free(g):continue
        sf+=1;short=[];tri=[]
        for i,e in enumerate(es):
            if i in charged:continue
            if types[i] in (0,1):short.extend(e)
            else:tri.extend(e)
        assert len(short)==len(set(short))
        if len(tri)!=len(set(tri)):
            # Construct explicit length-eight cycle via the two triangles.
            d=next(d for d in tri if tri.count(d)>1)
            i,j=[q for q,e in enumerate(es) if q not in charged and types[q]==2 and d in e][:2]
            paths=[]
            for q in (i,j):
                a,b,c=cs[q];u,v=es[q];port=a if d==u else b;other=b if d==u else a
                paths.append([l,c,other,port,d])
            cyc=paths[0]+paths[1][-2:0:-1]
            assert len(cyc)==8 and len(set(cyc))==8
            assert all(g[cyc[z]]>>cyc[(z+1)%8]&1 for z in range(8))
            octagons+=1
            continue
        assert len(short)//2<=l//2 and len(tri)//2<=l//2
        rankchecks+=1
print("connector_trials",tested,"square_free",sf,"explicit_octagons",octagons,"short_and_triangle_matchings",rankchecks)
