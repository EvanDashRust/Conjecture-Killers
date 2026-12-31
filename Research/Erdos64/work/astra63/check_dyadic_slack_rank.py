"""Finite controls for dyadic_slack_rank.md, standard library only."""
from itertools import combinations
from random import Random

def power(a): return 1 << (a-1).bit_length()

def cycle_masks(n,E):
    graph=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E):
        graph[u].append((v,i)); graph[v].append((u,i))
    out=set()
    def walk(a,u,S,F):
        for v,i in graph[u]:
            if v==a and S.bit_count()>=3: out.add(F|1<<i)
            elif v>a and not S>>v&1: walk(a,v,S|1<<v,F|1<<i)
    for v in range(n): walk(v,v,1<<v,0)
    return sorted(out)

def rank(n,E,M):
    x=list(range(n)); v=0
    for i,(u,w) in enumerate(E):
        if not M>>i&1: continue
        if x[u]==x[w]: v+=1
        else:
            a,b=x[u],x[w]; x=[a if t==b else t for t in x]
    return v

def union_list(cycles):
    def visit(i,S,F):
        yield S,F
        for j in range(i,len(cycles)):
            if not S&cycles[j]: yield from visit(j+1,S|cycles[j],F+(cycles[j],))
    return list(visit(0,0,()))

def val(P):
    i=0
    if not P: return 10**9
    while P.bit_count()%2==0:
        Q=0
        while P:
            hi=P.bit_length()-2
            P^=3<<hi; Q|=1<<hi
        i+=1; P=Q
    return i

def test(n,E,stats):
    stats[0]+=1
    m=len(E); full=(1<<m)-1; r=rank(n,E,full)
    C=cycle_masks(n,E); U=union_list(C)
    stats[1]+=len(U)
    supports=set()
    for S,_ in U: supports.symmetric_difference_update((S,))
    assert len(supports)==1<<r
    assert len(set(S for S,_ in U))==1<<r
    dyadic=any(power(x.bit_count())==x.bit_count() for x in C)
    stats[2]+=int(not dyadic)
    costs={x:power(x.bit_count())-x.bit_count() for x in C}
    losses={x:r-rank(n,E,full^x) for x in C}
    stats[3]+=sum(losses[x]==x.bit_count() for x in C)
    stats[4]+=sum(losses[x]<x.bit_count() for x in C)
    def evaluate(costs):
        P=0
        for _,fam in U: P^=1<<sum(costs[x] for x in fam)
        assert val(P)>=r
        return P
    P=evaluate(costs)
    if not dyadic:
        assert P&1 and P.bit_length()-1>=r
        p=1
        while p<=r:
            assert sum(P>>i&1 for i in range(p,P.bit_length(),p))%2
            p*=2
        f=sum(rank(n,E,full^sum(1<<e for e in J))==0 for J in combinations(range(m),r))
        assert (val(P)==r)==bool(f%2)
    for w in [[1]*m,[-1]*m,[(i**2+3*i-15) for i in range(m)]]:
        b={}
        for x in C:
            h=power(losses[x])
            b[x]=(sum(w[i] for i in range(m) if x>>i&1)-1)%h+1
            if not dyadic and all(y==-1 for y in w): assert b[x]<=costs[x]
        Q=evaluate(b)
        assert Q&1 and Q.bit_length()-1>=r
        stats[5]+=1
if __name__=='__main__':
    counters=[0]*6
    for n in range(1,6):
        E=list(combinations(range(n),2))
        for M in range(1<<len(E)):
            test(n,[e for i,e in enumerate(E) if M>>i&1],counters)
    print("orders through 5",counters)
    rng=Random(12251)
    for n in range(6,12):
        E=list(combinations(range(n),2))
        for _ in range(50):
            test(n,rng.sample(E,rng.randint(n,min(n+5,13))),counters)
    test(7,list(combinations(range(4),2))+[(0,4),(4,5),(5,6),(6,0)],counters)
    print("combined",counters)
    print("graphs, packings, dyadic-free, full rank losses, smaller rank losses, signed checks")
