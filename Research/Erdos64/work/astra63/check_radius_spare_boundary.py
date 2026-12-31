"""Enumerate all simple cycle lengths and distances for the extra-defect
control following radius_spare.md. The marked-center degree is also two.
"""
from collections import deque
edges=[(0,2),(0,5),(1,2),(1,7),(2,3),(3,4),(3,6),(4,6),(5,6),(5,7),(6,7)]
g=[set()for _ in range(8)]
for a,b in edges:
    g[a].add(b);g[b].add(a)
d=[8]*8;d[4]=0
q=deque([4])
while q:
    a=q.popleft()
    for b in g[a]:
        if d[b]>d[a]+1:d[b]=d[a]+1;q.append(b)
cycles=set()
for a in range(8):
    stack=[(a,(a,))]
    while stack:
        v,w=stack.pop()
        if len(w)>2 and a in g[v] and w[1]<w[-1]:cycles.add(w)
        stack.extend((b,w+(b,))for b in g[v]if b>a and b not in w)
lens=sorted(set(map(len,cycles)))
assert [a for a in range(8)if len(g[a])==2]==[0,1,4]
assert min(map(len,g))==2 and max(d)==3
assert lens==[3,5,6,7]
print("degrees",list(map(len,g)))
print("distances from 4",d)
print("cycles",len(cycles),"lengths",lens)
