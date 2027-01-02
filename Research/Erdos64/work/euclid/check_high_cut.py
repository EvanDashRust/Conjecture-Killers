"""Exact incidence tables and nonphysical split-cut and clock controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
from random import Random
import networkx as nx

out=Counter()
rng=Random(98864)


def incidence(k,home,weak):
    a=[0]*(k+1)
    a[home]=5-len(weak)
    for i in weak:
        a[i]+=1
    return tuple(a)


def options(k,home):
    nodes=[v for v in range(k+1) if v!=home]
    return [incidence(k,home,weak) for j in [1,2]
            for weak in combinations_with_replacement(nodes,j)]


def parts(seq):
    if len(seq)==1:
        yield [set(seq)]
        return
    a=seq[0]
    for q in parts(seq[1:]):
        yield [{a}]+q
        for i in range(len(q)):
            yield q[:i]+[q[i]|{a}]+q[i+1:]


def rainbow(pool,seq):
    if len(seq)==1:
        return True
    if len(pool)+1<len(seq):
        return False
    tips=pool[-1]
    reached=[i for i,v in enumerate(seq) if v&tips]
    for a,b in combinations(reached,2):
        kept=[v for i,v in enumerate(seq) if i not in (a,b)]
        if rainbow(pool[:-1],kept+[seq[a]|seq[b]]):
            return True
    return rainbow(pool[:-1],seq)


seen={}
def cut_table(k):
    if k not in seen:
        seen[k]=([[i for i in range(1,k+1) if mask>>(i-1)&1]
                  for mask in range(1,1<<k)],list(parts(list(range(k+1)))))
    return seen[k]


def cut_size(nodes,edges):
    # count all proper cuts missing node 0 by integer masks
    idx={v:i for i,v in enumerate(nodes)}
    assert idx[0]==0
    bits=[(1<<idx[a],1<<idx[b]) for a,b in edges]
    for m in range(2,1<<len(nodes),2):
        assert sum(bool(m&a)!=bool(m&b) for a,b in bits)>=3
    out["tested_cuts"]+=(1<<(len(nodes)-1))-1


def audit(k,assigned,extra,full):
    table=list(assigned)+list(extra)
    co,pi=cut_table(k)
    for group in co:
        b=[sum(col[i] for i in group) for col in table]
        if sum(0<x<=2 for x in b)<2 or not any(x in (3,4) for x in b):
            return False
    out["admitted"]+=1
    tips=[{i for i,x in enumerate(col) if x} for col in table]
    for q in pi:
        if len(q)>1:
            assert sum(sum(bool(a&t) for a in q)>=2 for t in tips)>=len(q)+1
            out["partitions"]+=1
    if full:
        for drop in combinations(range(len(table)),2):
            available=[t for i,t in enumerate(tips) if i not in drop]
            assert rainbow(available,[{i} for i in range(k+1)])
            out["rainbow"]+=1

    homes=[0,0,*range(1,k+1)]
    E=[]
    for i,r in zip(homes,assigned):
        E.extend((i,j) for j,z in enumerate(r) if i!=j for _ in range(z))
    u=Counter(b for a,b in E)
    v=Counter(a for a,b in E)
    if not extra:
        assert sum((u[i]-2)+(2-v[i]) for i in range(1,k+1))==v[0]-u[0]<=3
        assert all(u[i]>=2 for i in range(1,k+1))
        out["equality"]+=1
    if not full:
        return True
    D=nx.DiGraph()
    D.add_nodes_from(range(k+1))
    D.add_edges_from(E)
    classes=nx.condensation(D)
    r=classes.graph["mapping"][0]
    assert sum(classes.out_degree(j)==0 for j in classes if j!=r)<=len(extra)
    assert sum(classes.in_degree(j)==0 for j in classes if j!=r)<=2*max(0,len(extra)-1)

    err={0}
    W=0
    for col in extra:
        home=col.index(max(col))
        W+=5-col[home]
        if max(col)!=5:
            err.add(home)
        E.extend((home,j) for j,b in enumerate(col) if j!=home for _ in range(b))
    u=Counter(b for a,b in E)
    v=Counter(a for a,b in E)
    ordinary=set(range(k+1))-err
    assert all(u[i]>=2 and v[i]<=2 for i in ordinary)
    assert sum(u[i]-v[i] for i in ordinary)<=4+3*W
    regular={i for i in ordinary if u[i]==v[i]==2}
    left=lambda i: (i,1) if i in regular else i
    right=lambda i: (i,0) if i in regular else i
    nodes=list(range(k+1))
    edges=[(left(a),right(b)) for a,b in E]
    edges.extend((right(i),left(i)) for i in regular)
    cut_size(nodes,E)
    cut_size([i for i in nodes if i not in regular]+
             [(i,j) for i in sorted(regular) for j in range(2)], edges)
    out["split_tests"]+=1
    return True


# Every labeled assignment at equality through three nonroot components.
# Only the two labels at the root are quotiented by swapping them.
for k in (1,2,3):
    opts=[options(k,i) for i in range(k+1)]
    for first in combinations_with_replacement(opts[0],2):
        for other in product(*opts[1:]):
            out["tables"]+=1
            audit(k,first+other,[],k<=2 or rng.randrange(10)==0)
# Exact cut screens and trees for near-equality examples.
for _ in range(700):
    k=rng.randrange(2,6)
    anchors=[rng.choice(options(k,i)) for i in [0,0,*range(1,k+1)]]
    extra=[]
    for j in range(rng.randint(1,3)):
        b=[0]*(k+1)
        for t in range(5):
            b[rng.randrange(k+1)]+=1
        extra.append(tuple(b))
    if audit(k,anchors,extra,True):
        out["extra"]+=1

# One scanner with bounded gaps between activations. Weight is charged
# only at minus turns, counted here by their preassigned full movement.
for L in (10,12,15):
    for B in (12,20,25):
        target=2**25
        total=0
        num=0
        for j in range(2**25):
            total+=(j%2)+rng.randrange(B+1)
            num+=j%(2*L+4)==1
            if total>=target-20*L*B:
                break
        assert num>20*L*B
        for closure in range(10*L*B+1):
            gap=target-total-closure
            assert 0<=gap<=20*L*B<num
            out["prefix_bounds"]+=1
for r in range(1,21):
    for j in range(1,13):
        alpha=F(1,j)
        rho=F(1,r)
        eta=alpha*rho/100
        assert alpha*rho/2-5*eta>2*eta+2*3*eta
        assert alpha*rho/2-2*eta>0
        out["exponents"]+=1
print(dict(sorted(out.items())))
