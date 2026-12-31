"""Bounded controls for the aligned-order reduction. Only Python stdlib."""
from itertools import permutations
from collections import Counter

packet=[0,7,8,9,10,11,6,1,2,3,4,5,12,15,14,13]


def detached(P,Q,p,q):
    # Local incidence. p=1 means the first chosen contact on that rail
    # is entered from the preceding exterior. Missing ends are ignored.
    graph={x:[] for x in P}
    for word,s in ((P,p),(Q,q)):
        for a,b in zip(word[s::2],word[s+1::2]):
            graph[a].append(b)
            graph[b].append(a)
    remaining=set(P)
    while remaining:
        stack=[min(remaining)]
        closed=True
        while stack:
            x=stack.pop()
            if x not in remaining:continue
            remaining.remove(x)
            closed=closed and len(graph[x])==2
            stack.extend(graph[x])
        if closed:return True
    return False


def replay_packet(Q,parity):
    n=len(Q)
    assert all(t%2==i%2 for i,t in enumerate(Q))
    total=Counter()
    for b in range(1<<(n//2)):
        used=[x for x in Q if x%2==parity or b>>(x//2)&1]
        for i in (0,1):
            for j in (0,1):
                assert detached(sorted(used),used,i,j)
                total[i,j]+=1
    print("Required parity",parity,"blocked choices per incoming pattern",dict(total))
    forced=0
    for omitted in (-1,*Q):
        used=[v for v in Q if v!=omitted]
        for i in (0,1):
            for j in (0,1):
                assert detached(sorted(used),used,i,j)
                forced+=1
    print("At most one omission, blocked patterns",forced)


def solve(A,n):
    # Lx=d by row reduction.
    rows=[a|((a.bit_count()%2)<<i)|((a.bit_count()%2)<<n) for i,a in enumerate(A)]
    piv=[]
    done=0
    for i in range(n):
        p=next((j for j in range(done,n) if rows[j]>>i&1),-1)
        if p<0:continue
        rows[p],rows[done]=rows[done],rows[p]
        for j in range(n):
            if j!=done and rows[j]>>i&1:rows[j]^=rows[done]
        piv.append(i);done+=1
    assert all(rows[i]==0 for i in range(done,n))
    return sum((rows[j]>>n)<<i for j,i in enumerate(piv))


def main():
    replay_packet(packet,0)
    replay_packet([15-v for v in packet[::-1]],1)
    count=0
    for n in range(1,9):
        for Q in permutations(range(n)):
            rank=[Q.index(i) for i in range(n)]
            A=[sum(1<<j for j in range(n) if (j-i)*(rank[j]-rank[i])<0) for i in range(n)]
            x=solve(A,n)
            for t in (0,1):
                S=[i for i in range(n) if x>>i&1==t]
                T=[i for i in Q if x>>i&1==t]
                assert all((S.index(v)-T.index(v))%2==0 for v in S)
            count+=1
    print("Aligned bipartitions tested",count)
    print("No asymptotic lower coefficient inferred")


if __name__=="__main__":main()
