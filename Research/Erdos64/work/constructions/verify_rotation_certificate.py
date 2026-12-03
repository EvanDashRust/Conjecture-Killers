"""Check the odd facial dependency and the cubic clean subgraph on the crown graph."""
from collections import Counter,deque
from pathlib import Path
import json

root=Path(__file__).parent
data=json.loads((root/'quadrangulation_12.json').read_text())
rotation=data['orders'];faces=data['faces'];n=len(rotation)
assert n==12 and len(faces)==15
edges={tuple(sorted((u,v))) for u in range(n)for v in rotation[u]}
assert len(edges)==30
for u in range(6):
    assert set(rotation[u])==set(range(6,12))-{11-u}
for v in range(n):
    assert len(set(rotation[v]))==5 and all(v in rotation[w] for w in rotation[v])
def turns(a,v,b):
    return (rotation[v].index(a)-rotation[v].index(b))%5 in (1,4)
assert all(len(c)==len(set(c))==4 for c in faces)
assert all(turns(c[i-1],v,c[(i+1)%4])for c in faces for i,v in enumerate(c))
uses=Counter(tuple(sorted((v,c[i-1])))for c in faces for i,v in enumerate(c))
assert set(uses)==edges and set(uses.values())=={2}
for v in range(n):
    local=Counter(tuple(sorted((c[i-1],c[(i+1)%4])))for c in faces for i,w in enumerate(c)if w==v)
    assert len(local)==5 and set(local.values())=={1}
left={2:[7,8,10],3:[7,10,11],4:[8,10,11],5:[7,8,11]}
h=[set()for _ in rotation]
for u,neighbors in left.items():
    for v in neighbors:
        assert (u,v) in edges
        h[u].add(v);h[v].add(u)
assert set(map(len,h))=={0,3}
# A directed cycle in the dart graph is exactly a closed turning walk.
darts=[(u,v)for u,r in enumerate(h)for v in r]
next_dart={(u,v):[(v,w)for w in h[v]if turns(u,v,w)]for u,v in darts}
indegree=Counter(a for ns in next_dart.values()for a in ns)
q=deque(a for a in darts if not indegree[a]);ordered=[]
while q:
    a=q.popleft();ordered.append(a)
    for b in next_dart[a]:
        indegree[b]-=1
        if not indegree[b]:q.append(b)
assert len(ordered)==len(darts)==24
print('Verified 15 turning squares with even edge sums and a cubic subgraph with no closed turning walk.')
