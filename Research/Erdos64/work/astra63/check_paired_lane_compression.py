"""Finite controls for two-letter activation; no proof of an asymptotic input."""
from collections import defaultdict
from itertools import permutations, product
from math import gcd
from random import Random

assert __debug__
rng=Random(678)

def circ(word, orient, visit):
    # Use unit skeleton intervals with one switch cut at each letter.
    # Connect left ports at that cut to one another, likewise right.
    arcs=[]
    current={a:(a,0,"in") for a in 'ACD'}
    for j,L in enumerate(word):
        a,b=L
        before={x:(x,j,"before") for x in (a,b)}
        after={x:(x,j,"after") for x in (a,b)}
        arcs.extend((current[x],before[x]) for x in (a,b))
        arcs.extend([(before[a],before[b]),(after[a],after[b])])
        current.update(after)
    left={a:(a,0,"in") for a in 'ACD'}
    right={a:(a,0,"out") for a in 'ACD'}
    for a in 'ACD':
        arcs.append((current[a],right[a]))
    enter=lambda a:(left[a] if orient[a] else right[a])
    leave=lambda a:(right[a] if orient[a] else left[a])
    arcs.extend((leave(a),enter(b)) for a,b in zip(visit,visit[1:]+visit[:1]))
    graph=defaultdict(list)
    for a,b in arcs:
        graph[a].append(b);graph[b].append(a)
    assert all(len(lst)==2 for lst in graph.values())
    comp=0; todo=set(graph)
    while todo:
        comp+=1;Q=[todo.pop()]
        while Q:
            for x in graph[Q.pop()]:
                if x in todo: todo.remove(x);Q.append(x)
    return comp

tours=0
for block in permutations("ACD"):
    for signs in product([0,1],repeat=3):
        bits=dict(zip("ACD",signs))
        A=block.index("A")
        if bits["A"] in (bits["C"],bits["D"]):
            f="AC" if bits["A"]==bits["C"] else "AD"
            g="AD" if f=="AC" else "AC"
            assert all(circ(w,bits,block)==1 for w in ([f],[f,g,f],[f,g,f,g,f]))
        else:
            first=block[(A+(1 if bits["A"] else 2))%3]
            f="A"+first
            g="AD" if f=="AC" else "AC"
            assert all(circ(w,bits,block)==1 for w in ([f,g],[f,g,f,g]))
        tours+=1
print("two-letter tours",tours)

def menu():
    X=[];Y=[];r=[]
    x=y=0;h=0
    for i in range(5):
        x+=rng.randrange(160,260)
        y+=rng.randrange(160,260)
        if i==2 and rng.choice([0,1]):
            a,b,c=rng.sample(range(1,10),3)
            role=rng.choice([0,1,2])
            a,b,c=[(u if j!=role else rng.choice((1,2))) for j,u in enumerate((a,b,c))]
            d=rng.randrange(1,16)
            h=d-a-b
            X.append((x,x+d)); Y.append((y,y));r.append((a+c,b+c))
        elif i==2:
            p=rng.choice((1,2));X.append((x,));Y.append((y,));r.append((p,))
        else:
            X.append((x,));Y.append((y,));r.append((rng.randrange(1,16),))
    S=set()
    for i in range(5):
        for j in range(i+1,5):
            for a,b in product(range(len(X[i])),range(len(X[j]))):
                s=X[j][b]-X[i][a]+Y[j][b]-Y[i][a]-r[i][a]-r[j][b]
                S.add(s)
                if (i,j)==(0,1):S.add(s+h)
    assert min(S)>0 and max(S)>=2*min(S)
    g=gcd(*(x-min(S) for x in S))
    assert g and (4%g==0 or any((min(S)+2*u)%g==0 for u in (1,2)))
    return S

for i in range(10000):
    X,Y=menu(),menu()
    assert 1<=gcd(*(x+y for x in X for y in Y))<=8
print("two-rail price menu pairs",10000)
for n in range(2,9):
    for p in permutations(range(n)):
        variation=sum(abs(a-b) for a,b in zip(p,p[1:]))
        cut=sum(1 for i in range(n-1) for a,b in zip(p,p[1:]) if min(a,b)<=i<max(a,b))
        assert variation==cut
print("variation identity through eight positions")
print("OK; no comparison-order or mesh certification")
