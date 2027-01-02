"""Finite parity, switched ladders and three distinct crossing jumps."""
from collections import Counter
from itertools import combinations, product
from random import Random


C = Counter()
rng = Random(6426)


def adjacency(edges):
    G = {}
    for x,y in edges:
        assert x!=y
        G.setdefault(x,set()).add(y)
        G.setdefault(y,set()).add(x)
    return G


def consecutive(P):
    return list(zip(P,P[1:]))


def parity(q, mapping):
    n=4*q-3
    hubs=list(range(0,n,4))
    dummies=list(range(2,n,4))
    sats=list(range(1,n,2))
    G=adjacency(consecutive(range(n))+[(a,b) for a,b in zip(sats,mapping)])
    assert all(len(G[t])==3 for t in sats)
    count = 0
    def visit(W):
        nonlocal count
        x=W[-1]
        if x==n-1:
            if len(W)==n:
                edge={tuple(sorted(e)) for e in consecutive(W)}
                assert all((d-1,d) in edge and (d,d+1) in edge for d in dummies)
                omit=sum((v,v+1) not in edge for v in range(n-1))
                if W!=list(range(n)):
                    assert 0<omit<=2*(q-1)
                    C['repeated hub turns']+=sum(
                        (x-1,x) not in edge and (x,x+1) not in edge
                        for x in hubs[1:-1])
                count+=1
            return
        for y in G[x]:
            if y not in W:
                visit(W+[y])
    visit([0])
    assert count>=2 and count%2==0
    C['parity instances']+=1
    C['other paths']+=count-1

def ladder(records,chronological):
    # Two nondecreasing rail coordinates except for tiny inversions.
    for i,j in combinations(records,2):
        a,b,p=i
        x,y,q=j
        if (a-x)*(b-y)<0:
            assert abs(a-x)+abs(b-y)<=p+q
    keep=[]
    choice={}
    for i in sorted(range(len(records)),key=lambda i:records[i][2]):
        x,y,p=records[i]
        for j in keep:
            a,b,q=records[j]
            if abs(a+b-x-y)<=p+q:
                assert max(abs(x-a),abs(y-b))<=2*p
                choice[i]=j
                C['discarded rungs']+=1
                break
        else:
            choice[i]=i
            keep.append(i)
    keep.sort(key=lambda j:sum(records[j][:2]))
    selected=[records[j] for j in keep]
    k=len(keep)
    assert all(a[0]<=b[0] and a[1]<=b[1] for a,b in consecutive(selected))
    # Chronological cost uses alternating shared rail and one price per rung.
    pairs=consecutive(chronological)
    w=sum(row[2] for row in records)
    w+=sum(abs(records[i][l%2]-records[j][l%2]) for l,(i,j) in enumerate(pairs))
    proj=[records[choice[i]] for i in chronological]
    cost=sum(abs(a[l%2]-b[l%2]) for l,(a,b) in enumerate(consecutive(proj)))
    minimum=sum(min(b[0]-a[0],b[1]-a[1]) for a,b in consecutive(selected))
    assert minimum<=cost<=4*w
    D=[b[0]-a[0]-b[1]+a[1] for a,b in consecutive(selected)]
    Z={q:sum(abs(sum(D[i:i+q])) for i in range(k-q)) for q in (2,3)}
    if k>=4:
        assert sum(map(abs,D))<=3*Z[3]+4*Z[2]
    E=0
    for q,rail,color in product((2,3),(0,1),range(5)):
        gain=0
        last=[-1,-1]
        for i in range(color,k-q,5):
            a,b=selected[i],selected[i+q]
            amount=b[1-rail]-a[1-rail]-(b[rail]-a[rail])
            if amount<=0: continue
            for j in range(2):
                assert last[j]<a[j]<b[j]
                last[j]=b[j]
            gain+=amount+a[2]+b[2]
            C['positive detours']+=1
        E=max(E,gain)
    assert max(Z.values())<=10*E
    M=max((max(abs(x-a),abs(y-b))
           for (x,y,p),(a,b,q) in combinations(records,2)
           if min(abs(x-a),abs(y-b))<=4*w), default=0)
    span=max(max(v[j] for v in records)-min(v[j] for v in records)
             for j in (0,1))
    assert span<=20*w+70*E+(k<4)*2*M
    C['ladder lists']+=1
    if k>=4:C['large selected lists']+=1


def switch_tests():
    for _ in range(1500):
        n=rng.randint(3,40)
        x=y=0
        F=[]
        for i in range(n):
            if i%2:
                y+=rng.randint(10,40)
                x+=rng.randrange(2)
            else:
                x+=rng.randint(10,40)
                y+=rng.randrange(2)
            F.append((x,y,rng.randint(1,12)))
        order=list(range(n))
        if rng.randrange(3)==1:rng.shuffle(order)
        ladder(F,order)
    for j in range(25):
        ladder([(x+2,x,3) if x%2==0 else (x,x+1,3)
                for x in range(10+j)],list(range(10+j)))

def triple(k):
    for a,b,c in product(range(1,6),repeat=3):
        T=[k//2-a,k//2+c,3*k//2-b,3*k//2+a,5*k//2-c,5*k//2+b]
        circumference=3*k
        for p in (1,2):
            edges=consecutive(range(circumference))+[(circumference-1,0)]
            for i in range(3):
                inside=[] if p==1 else [circumference+i]
                edges+=consecutive([T[i]]+inside+[T[i+3]])
            G=adjacency(edges)
            moved=[]
            for i in (0,4,2):
                j=(i+3)%6
                moved.append(T[i])
                if p==2:moved.append(circumference+i%3)
                moved+=list(range(T[j],T[j+1] if j<5 else circumference))
                if j==5:moved+=list(range(T[0]))
            assert len(moved)==len(set(moved))
            assert all(b in G[a] for a,b in consecutive(moved+[moved[0]]))
            assert circumference-len(moved)==sum(T[i+1]-T[i] for i in (0,2,4))-3*p
            if 0<circumference-len(moved)<k:C['strict circular lifts']+=1


if __name__=='__main__':
    assert __debug__
    for q in range(2,6):
        rows=[[4*j for j in range(q) if j!=i]
              for h in range(q-1) for i in (h,h+1)]
        for v in (product(*rows) if q<=4 else
                  (tuple(rng.choice(w) for w in rows) for _ in range(80))):
            parity(q,v)
    switch_tests()
    triple(50)
    for key in sorted(C):print(key,C[key])
