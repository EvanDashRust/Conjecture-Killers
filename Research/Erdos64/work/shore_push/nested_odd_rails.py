"""Verify the planar cubic marked-edge obstruction on 28 vertices."""
from collections import Counter
from itertools import combinations


def cycle_edges(seq):
    return list(zip(seq,seq[1:]+seq[:1]))


rims=[list(range(lo,hi)) for lo,hi in ((0,5),(5,14),(14,23),(23,28))]
I=[0,1,4,5,6]; O=[2,3,7,8]
matched=[(list(range(5)),I),(O,O),(I,list(range(5)))]
faces=[rims[0][::-1],rims[-1][:]]
edges={tuple(sorted(e)) for r in rims for e in cycle_edges(r)}


def arc(rim,a,b):
    seq=[rim[a]]
    while a!=b:
        a=(a+1)%len(rim);seq.append(rim[a])
    return seq


for i,(x,y) in enumerate(matched):
    a,b=rims[i:i+2]
    for j,(p,q) in enumerate(zip(x,y)):
        k=(j+1)%len(x)
        edges.add(tuple(sorted((a[p],b[q]))))
        faces.append(arc(a,p,x[k])+arc(b,q,y[k])[::-1])

n=28
adj=[set() for _ in range(n)]
for a,b in edges:
    adj[a].add(b);adj[b].add(a)
assert all(len(row)==3 for row in adj)
assert all(len(f)==len(set(f)) for f in faces)
directed=Counter(e for f in faces for e in cycle_edges(f))
assert len(directed)==2*len(edges) and set(directed.values())=={1}
assert n-len(edges)+len(faces)==2
assert [len(f) for f in faces if len(f)%2]==[5,5]


def reach(start,deleted):
    seen={start}; todo=[start]
    while todo:
        v=todo.pop()
        for w in adj[v]-deleted-seen:
            seen.add(w);todo.append(w)
    return seen


for pair in combinations(range(n),2):
    deleted=set(pair);start=next(i for i in range(n) if i not in deleted)
    assert len(reach(start,deleted))==n-2

s,t=rims[-1][:2]
odd=[]
for root in set(range(n))-{s,t}:
    def walk(path,used):
        v=path[-1]
        if len(path)>=3 and root in adj[v] and len(path)%2 and path[1]<path[-1]:
            odd.append(frozenset(used))
        for w in adj[v]-used-{s,t}:
            if w>root:walk(path+[w],used|{w})
    walk([root],{root})
outside=[reach(s,C) for C in odd]
disjoint=0
for i,j in combinations(range(len(odd)),2):
    if odd[i].isdisjoint(odd[j]):
        disjoint+=1
        assert odd[i].isdisjoint(outside[j]) or odd[j].isdisjoint(outside[i])
assert disjoint
print('vertices, edges, marked st',n,len(edges),(s,t))
print('facial length counts',sorted(Counter(map(len,faces)).items()))
print('odd cycles avoiding st endpoints, disjoint pairs',len(odd),disjoint)
