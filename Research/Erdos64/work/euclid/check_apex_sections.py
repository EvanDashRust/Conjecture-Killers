"""Small topology, parity, interval and exact descent controls. No asymptotic calls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(651010)
out=Counter()


def paths(g,s,t):
    return list(nx.all_simple_paths(g,s,t))


# Test the real one-segment bypass in EndAccessChain at a forbidden edge.
for g in nx.graph_atlas_g():
    if not 3<=len(g)<=7 or not nx.is_biconnected(g) or g.size()>11:
        continue
    s,t=rng.sample(sorted(g),2)
    pool=paths(g,s,t)
    p=max(pool,key=len)
    ix={x:i for i,x in enumerate(p)}
    c=max(map(len,nx.simple_cycles(g)))
    for i,(a,b) in enumerate(zip(p,p[1:])):
        h=g.copy()
        h.remove_edge(a,b)
        bypass=nx.shortest_path(h,s,t)
        hits=[(j,ix[v]) for j,v in enumerate(bypass) if v in ix]
        (j,x),(k,y)=next((l,r) for l,r in zip(hits,hits[1:]) if l[1]<=i<r[1])
        trial=p[:x]+bypass[j:k+1]+p[y+1:]
        assert nx.is_simple_path(h,trial)
        assert 3<=y-x+k-j<=c and len(p)-len(trial)<=c
        out["bypasses"]+=1


# Genuine end-access pairing. The access at either of the two needed
# interfaces may have to be obtained from the opposite one.
for n in range(5,11):
    for trial in range(20):
        whole=nx.Graph()
        hits=[]
        bounds=[]
        sets=[]
        for j in range(4):
            g=nx.random_labeled_tree(n,seed=rng)
            for _ in range(2):
                g.add_edge(*rng.sample(range(n),2))
            g=nx.relabel_nodes(g,{i:i+n*j for i in g})
            a,b,v=rng.sample(sorted(g),3)
            p,q,r=[max(paths(g,u,w),key=len) for u,w in ((a,b),(a,v),(b,v))]
            assert abs(len(q)-len(r))<=len(p)-1
            whole=nx.compose(whole,g)
            whole.add_edge(-1,v)
            if j:
                whole.add_edge(sets[-1][1],a)
            sets.append((a,b,v,q,r,p))
            bounds.append(max(len(q),len(r))-len(p))
        for j in (0,2):
            a,b,v,q,r,p=sets[j]
            A,B,V,Q,R,P=sets[j+1]
            sequence=r[::-1]+Q
            assert nx.is_simple_path(whole,sequence)
            assert nx.is_simple_path(whole,[-1]+sequence)
            assert whole.has_edge(V,-1) and len(sequence)-1>=bounds[j]+bounds[j+1]
            hits.append(set(sequence))
            out["returns"]+=1
        assert hits[0].isdisjoint(hits[1])


# Direct test of the offer image collision implications.
for i,j in combinations(range(65),2):
    for a in (1,2,4,8,16):
        for b in (1,2,4,8,16):
            first={i+a,i-a+128}
            second={j+b,j-b+128}
            assert len(first|second)>=3
            if first&second:
                price=a+b+j-i
                assert price>=4 and price&(price-1)==0
                out["collisions"]+=1
            out["image_pairs"]+=1

# Verify the exact exponent margins.
for i in range(1,250):
    s=F(i,1000)
    q=s/4
    w=q*q/100
    J=-(-3//q)
    assert q+2*J*w<s/2
    assert q*J/2>1
    assert 0<w/11<w<q
    for j in range(J+1):
        assert s-2*j*w-q>q
    out["exponents"]+=1

# Check the density selection when a recurring residue forces skipped levels.
def spacing(points,P,g,keep,boxes):
    cur=list(points)
    base=0
    while True:
        t=4*P//boxes
        if t<2:
            return False
        groups=[[] for _ in range(boxes)]
        for x in cur:
            groups[(x-base)//t].append(x)
        best=max(range(boxes),key=lambda i:len(groups[i]))
        if len(groups[best])*2*boxes*boxes<=len(cur)*(2*boxes+1):
            assert min(map(len,groups))*2*boxes>=len(cur)
            left=groups[0][-1]
            right=groups[boxes//4+2][0]
            assert P+t<=right-left<=P+3*t
            assert P%g==keep
            assert sum(left<x<right for x in cur)*8>=len(cur)
            out["point_selections"]+=1
            return True
        base+=best*t
        P=t//4
        while P and P%g!=keep:
            P//=2
        if not P:
            return False
        choices=[[] for _ in range(t//(4*P))]
        for x in groups[best]:
            choices[(x-base)//(4*P)].append(x)
        j=max(range(len(choices)),key=lambda i:len(choices[i]))
        cur=choices[j]
        base+=j*4*P
        out["increases"]+=1


for g in (1,2,3,5,7,12,20):
    for b in (16,32,64):
        P=2**36
        # Equal weights in small cells, with the first (macroscopic) half
        # empty to force at least one strict density change.
        vals=[2*P+(2*P)*i//16384 for i in range(16384)]
        assert spacing(vals,P,g,P%g,b)
print(dict(sorted(out.items())))
