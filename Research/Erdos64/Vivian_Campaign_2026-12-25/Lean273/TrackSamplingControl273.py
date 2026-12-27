"""Independent controls for positive-turn charge and deep-segment sampling.
All tracks use actual socket pairs on disjoint chorded six-cycles.
Random diagrams may contain dyadics; only conditional tests are claimed."""
from itertools import combinations,product
from random import Random
from collections import defaultdict

rng=Random(273)
# Independently compute path prices in C6+02.
g=[set() for _ in range(6)]
for i in range(6):g[i].add((i+1)%6);g[(i+1)%6].add(i)
g[0].add(2);g[2].add(0)
def menu(a,b):
    out=set()
    def dfs(v,seen,d):
        if v==b:out.add(d+1);return
        for u in g[v]-seen:dfs(u,seen|{u},d+1)
    dfs(a,{a},0);return tuple(sorted(out))
K={tuple(sorted((a,b))):menu(a,b) for a,b in combinations((1,4,3,5),2)}
assert K[(1,3)]==K[(1,5)]==(3,4,5,6)
assert K[(3,4)]==K[(4,5)]==(2,5,6)
assert K[(1,4)]==(4,5) and K[(3,5)]==(3,4,5)
print("physical_turn_menus",K)
A,R,S,W=(2,5,6),(3,4,5,6),(4,5),(3,4,5)
def plus(bits,m):return sum_or(bits<<v for v in m)
def sum_or(vals):
    out=0
    for v in vals:out|=v
    return out
Dmask=sum(1<<(1<<k) for k in range(2,12))
checked=misses=0;abits=1
for a in range(25):
    rbits=abits
    for r in range(25):
        sbits=rbits
        for s in range(25):
            wbits=sbits
            for w in range(25):
                if a+r+s+w>=2:
                    checked+=1
                    if not wbits&Dmask:
                        misses+=1
                        assert 2*a<=3*s+w
                wbits=plus(wbits,W)
            sbits=plus(sbits,S)
        rbits=plus(rbits,R)
    abits=plus(abits,A)
print("price_multisets",checked,"dyadic_misses",misses,"charge_failures",0)

def diagram(p,sites,star=False):
    # each site belongs to two distinct tracks; no pair appears >2.
    assert all(a!=b for a,b in sites)
    assert max(__import__('collections').Counter(tuple(sorted(x)) for x in sites).values())<=2
    ts=[[] for _ in range(p)]
    pos=[];sock={}
    for i,(a,b) in enumerate(sites):
        ts[a].append(i);ts[b].append(i)
        if star or rng.randrange(2)==0:pos.append(a);first,second=a,b
        else:pos.append(b);first,second=b,a
        q=(3,4) if rng.randrange(2)==0 else (4,3)
        u=(1,5) if rng.randrange(2)==0 else (5,1)
        sock[first,i]=q;sock[second,i]=u
    for t in ts:rng.shuffle(t)
    return ts,pos,sock

def make_sample(p,sites,ts,pos,sock,mask,l):
    selected={i for i in range(p) if mask>>i&1}
    marks={i for i,(a,b) in enumerate(sites) if a in selected and b in selected}
    # edge = (left mark,right mark,track,open interior,socket left,socket right)
    edges=[];boundary=[]
    for t in selected:
        xs=ts[t];ix=[j for j,x in enumerate(xs) if x in marks]
        if not ix:boundary.append((t,xs));continue
        boundary.extend([(t,xs[:ix[0]]),(t,xs[ix[-1]+1:])])
        for a,b in zip(ix,ix[1:]):
            edges.append((xs[a],xs[b],t,xs[a+1:b],sock[t,xs[a]][1],sock[t,xs[b]][0]))
    adj=defaultdict(list)
    for j,(a,b,*_) in enumerate(edges):
        assert a!=b;adj[a].append((b,j));adj[b].append((a,j))
    def reachable(a,b,remove):
        seen={a};todo=[a]
        while todo:
            x=todo.pop()
            for y,j in adj[x]:
                if j!=remove and y not in seen:seen.add(y);todo.append(y)
        return b in seen
    bridge={j for j,(a,b,*_) in enumerate(edges) if not reachable(a,b,j)}
    assert len(bridge)<=len(selected)
    assert len(edges)<=2*len(marks)
    nonbridge=sum(sum(pos[x]==t for x in interior) for j,(a,b,t,interior,*_) in enumerate(edges) if j not in bridge)
    segments=boundary+[(t,interior) for j,(a,b,t,interior,*_) in enumerate(edges) if j in bridge]
    assert len(segments)<=3*len(selected)
    trim=deep=0
    for t,seg in segments:
        pp=[x for x in seg if pos[x]==t]
        cut=min(len(pp),2*l);trim+=cut
        if len(pp)<=2*l:continue
        for x in pp[l:-l]:
            deep+=1
            full=[y for y in ts[t] if pos[y]==t]
            j=full.index(x)
            window=full[j-l:j+l+1]
            assert len(window)==2*l+1
            assert all(y in pp and y not in marks for y in window)
            others={next(a for a in sites[y] if a!=t) for y in window}
            assert len(others)>=l+1 and not(others&selected)
    Z=sum(pos[i] in selected and i not in marks for i in range(len(sites)))
    assert Z==nonbridge+trim+deep and trim<=6*l*len(selected)
    return marks,edges,bridge,adj,nonbridge,trim,deep,Z

def check_circuits(edges,adj,pos,sock,marks,bridge):
    circuits=set()
    for start in adj:
        def dfs(v,seen,es):
            for w,j in adj[v]:
                if j in es:continue
                if w==start and len(es)>=1:circuits.add(tuple(sorted(es+[j])))
                elif w not in seen and w>=start:dfs(w,seen|{w},es+[j])
        dfs(start,{start},[])
    clean=True
    for circ in circuits:
        mslots=defaultdict(list);inter=set();bits=1;apos=0
        for j in circ:
            a,b,t,xs,u,v=edges[j]
            mslots[a].append(u);mslots[b].append(v)
            for x in xs:
                assert x not in marks and x not in inter;inter.add(x)
                if pos[x]==t:bits=plus(bits,A);apos+=1
                else:bits=plus(bits,R)
        s=w=0
        for v,ss in mslots.items():
            assert len(ss)==2 and len(set(ss))==2
            pair=tuple(sorted(ss));bits=plus(bits,K[pair])
            s+=pair==(1,4);w+=pair==(3,5)
        if not bits&Dmask:assert 2*apos<=3*s+w
        else:clean=False
    if clean:
        assert sum(sum(pos[x]==t for x in xs) for j,(a,b,t,xs,*_) in enumerate(edges) if j not in bridge)<=2*len(marks)
    return len(circuits),clean

def check_even(edges,marks,bridge):
    if len(edges)>13:return 0
    counts=[0]*len(edges);total=0;shit=whit=0
    for subset in range(1<<len(edges)):
        deg=defaultdict(int);socks=defaultdict(set)
        for j,(a,b,t,xs,u,v) in enumerate(edges):
            if subset>>j&1:
                deg[a]^=1;deg[b]^=1
                socks[a].add(u);socks[b].add(v)
        if any(deg.values()):continue
        total+=1
        for j in range(len(edges)):counts[j]+=subset>>j&1
        for v in marks:
            shit+={1,4}<=socks[v]
            whit+={3,5}<=socks[v]
    for j,n in enumerate(counts):assert n==0 if j in bridge else 2*n==total
    assert 3*shit+whit<=2*len(marks)*total
    return total

small=[]
for _ in range(50):
    p=rng.choice((4,5,6,7))
    pairs=list(combinations(range(p),2))*2;rng.shuffle(pairs)
    sites=pairs[:rng.randint(3,min(len(pairs),12))]
    small.append((p,sites,False))
big=[(12,[(0,t) for t in range(1,12) for _ in range(2)],True)]
tests=circuits=clean=even=deepCases=0
for p,sites,star in small+big:
    ts,pos,sock=diagram(p,sites,star)
    n=len(sites);weighted_m=weighted_q=weighted_Z=weighted_deep=weighted_trim=0
    for mask in range(1<<p):
        l=8
        m,e,b,adj,v,trim,deep,Z=make_sample(p,sites,ts,pos,sock,mask,l)
        q=mask.bit_count();wt=7**(p-q)
        weighted_m+=wt*len(m);weighted_q+=wt*q;weighted_Z+=wt*Z
        weighted_deep+=wt*deep;weighted_trim+=wt*trim
        tests+=1;deepCases+=deep>0
        if not star:
            k,c=check_circuits(e,adj,pos,sock,m,b);circuits+=k;clean+=c
            even+=check_even(e,m,b)
    denom=8**p
    assert weighted_m*64==n*denom
    assert weighted_q*8==p*denom
    assert weighted_Z*64==7*n*denom
    assert weighted_deep*8**10<=7**9*n*denom
    assert weighted_trim<=48*weighted_q
print("track_diagrams",len(small)+len(big),"samples",tests,"expanded_circuits",circuits,"price_clean_samples",clean,"even_subsets",even,"nonzero_deep_samples",deepCases,"failures",0)
num=5*8**8-7**9
print("exact_constant_numerator",num,"denominator",8**9,"margin_74",74*num-24*8**9)
assert 74*num>=24*8**9
