from itertools import combinations, product
from random import Random

def pc(x): return x.bit_count()
def paid(x): return max(0,3-x) if x else 0
def df(x): return max(0,3-x)
checks=0
for t in product(range(5),repeat=4):
    if sum(t)>=12:
        assert sum(map(paid,t))<=2
        checks+=1
print("four_free_count_vectors",checks)
masks=[m for m in range(16) if pc(m)>=3]
triple=exact=leafless=0
for rr in product(masks,repeat=3):
    t=[sum(m>>d&1 for m in rr) for d in range(4)]
    z=sum(map(paid,t))
    assert z<=3
    triple+=1
    if z==3:
        exact+=1
        assert min(t)>=1 and sum(t)==9
        if min(t)>=2:
            leafless+=1
            assert sorted(t)==[2,2,2,3]
print("triple_masks",triple,"exact",exact,"leafless_exact",leafless)
count=0
for old in product(range(2,5),repeat=4):
    if sum(map(df,old))!=3:continue
    for p in product(range(4),repeat=4):
        if sum(df(x+y) for x,y in zip(old,p))<2:continue
        for q in product(range(4),repeat=4):
            if sum(df(x+y) for x,y in zip(old,q))<2:continue
            assert 2+sum(df(x+y+z) for x,y,z in zip(old,p,q))>=3
            count+=1
print("two_charged_union_tests",count)

def graph(n,edges):
    g=[0]*n
    for a,b in edges:
        assert a!=b and not (g[a]>>b&1)
        g[a]|=1<<b;g[b]|=1<<a
    return g

def inner(g,s):
    return sum(pc(g[i]&s) for i in range(len(g)) if s>>i&1)//2

def deficit(g,s):
    return sum(df(pc(g[i]&s)) for i in range(len(g)) if s>>i&1)

def strict(g):
    all=(1<<len(g))-1
    if min(map(pc,g))<2 or deficit(g,all)!=2:return False
    return all_compat(g,all)
def all_compat(g,universe):
    return all(deficit(g,s)>=3 for s in range(1,universe))

def comps(g,s):
    out=[]
    while s:
        f=s&-s;r=0
        while f:
            r|=f
            f=sum_or(g[i] for i in range(len(g)) if f>>i&1)&s&~r
        out.append(r);s&=~r
    return out

def sum_or(gen):
    r=0
    for x in gen:r|=x
    return r

def inspect(g):
    assert strict(g)
    n=len(g);universe=(1<<n)-1
    b=[df(pc(x)) for x in g]
    hist={};tight3=tight4=threefree=0
    for k in (3,4):
        if n<=k:continue
        for D in combinations(range(n),k):
            ds=sum(1<<i for i in D)
            cs=comps(g,universe^ds)
            assert len(cs)<=k
            if len(cs)<2:continue
            hist[k,len(cs)]=hist.get((k,len(cs)),0)+1
            free=[c for c in cs if sum(b[i] for i in range(n) if c>>i&1)==0]
            if k==3 and len(cs)==3 and len(free)==2:
                tight3+=1
                for d in D:
                    assert all(pc(g[d]&c)==1 for c in free)
                    assert not(g[d]&ds)
            if k==4 and len(cs)==4:
                tight4+=1;assert len(free)<=3
            if k==4 and len(free)==3 and len(cs)>=4:
                threefree+=1
                support=[sum(1<<j for j,d in enumerate(D) if g[d]&c) for c in free]
                misses=[15^m for m in support]
                assert all(pc(m)==1 for m in misses)
                assert len(set(misses))==3
                s=ds|sum_or(free)
                assert deficit(g,s)==3
                assert min(pc(g[i]&s) for i in range(n) if s>>i&1)>=2
    return hist,tight3,tight4,threefree

# Physical cap examples: each triangle connects once to its selected labels.
def motif(k,free_masks,E_edges,E_attach):
    edges=[];p=k
    for m in free_masks:
        D=[i for i in range(k) if m>>i&1]
        vs=[p,p+1,p+2];p+=3
        edges+=list(combinations(vs,2))
        edges+=list(zip(vs,D))
    nextra=1+max([x for e in E_edges for x in e]+[x for x,d in E_attach])
    edges += [(p+x,p+y) for x,y in E_edges]
    edges += [(p+x,d) for x,d in E_attach]
    return graph(p+nextra,edges)
fixtures=[
("three_gate_two_free",motif(3,[7,7],[(0,1),(1,2)],[(0,0),(1,1),(2,2)])),
("four_gate_three_free_two_defects_in_E",motif(4,[14,13,11],[(0,1),(1,2)],[(0,0),(1,1),(2,2)])),
("four_gate_three_free_one_defect_in_E",motif(4,[14,13,11],[(0,1)],[(0,0),(0,1),(1,0)]))]
for name,g in fixtures:
    ok=strict(g);print(name,"n",len(g),"strict",ok,"degrees",list(map(pc,g)))
    if ok:print("  exact_graph_checks",inspect(g))
# Sample strict high-degree examples by adding edges to randomly generated cubic caps minus st.
rng=Random(272);tested=accepted=high=t3=t4=tf=0
for n in (8,10,12):
    valid=0
    while valid<60:
        stubs=[0,0,1,1]+[v for v in range(2,n) for _ in range(3)]
        rng.shuffle(stubs);edges=[];seen={(0,1)}
        for q in range(0,len(stubs),2):
            a,b=sorted(stubs[q:q+2])
            if a==b or (a,b) in seen:break
            seen.add((a,b));edges.append((a,b))
        else:valid+=1
        if len(edges)!=len(stubs)//2:continue
        g=graph(n,edges);tested+=1
        if not strict(g):continue
        accepted+=1
        if rng.random()<.9:
            poss=[(i,j) for i,j in combinations(range(2,n),2) if not g[i]>>j&1]
            rng.shuffle(poss)
            for i,j in poss[:8]:
                h=g.copy();h[i]|=1<<j;h[j]|=1<<i
                if strict(h):g=h;break
        if max(map(pc,g))>3:high+=1
        hist,x,y,z=inspect(g);t3+=x;t4+=y;tf+=z
print("synthetic_random",tested,"strict",accepted,"high_degree",high,"tight3",t3,"tight4",t4,"three_free",tf,"failures",0)
