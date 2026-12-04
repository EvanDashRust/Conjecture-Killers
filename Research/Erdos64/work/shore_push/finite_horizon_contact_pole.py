"""Build a genuinely cubic two-shore calibration from the saved Hamiltonian pole."""
from collections import Counter, deque
from pathlib import Path
import json

def main():
    saved=json.loads(Path(__file__).with_name("central_gap_chords.json").read_text())
    mates=saved["mates"]
    size=2*len(mates)
    edges=[(i,i+1) for i in range(size-1)]+list(enumerate(mates))
    sample=[0,968,969,970,971,972,973,974,975,976,977,978,4,3,2,1]
    d=4
    adj=[]
    def sites(count):
        start=len(adj)
        adj.extend(set() for _ in range(count))
        return list(range(start,start+count))
    def link(i,j):
        assert i!=j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)
    def shore():
        top=sites(d+1)
        bottom=sites(d-1)
        for i,j in zip(bottom,bottom[1:]):
            link(i,j)
        for i,j in zip(top,[bottom[0]]+bottom+[bottom[-1]]):
            link(i,j)
        spine=[top[0]]
        witness=None
        for k in range(d):
            mod=sites(size)
            for i,j in edges:
                link(mod[i],mod[j])
            link(top[k],mod[0])
            link(mod[-1],top[k+1])
            spine+=mod+[top[k+1]]
            if witness is None:
                witness=[mod[i] for i in sample]
        return top,bottom,spine,witness
    a,ax,p,cycle=shore()
    b,bx,q,_=shore()
    link(a[0],b[0])
    link(a[-1],b[-1])
    for path in (p,q):
        assert len(path)-1==d*(size+1) and len(set(path))==len(path)
        assert all(y in adj[x] for x,y in zip(path,path[1:]))
    assert len(set(cycle))==len(cycle)==16
    assert all(y in adj[x] for x,y in zip(cycle,cycle[1:]+cycle[:1]))
    assert all(len(neighbors)==3 for neighbors in adj)
    feet={y for x in ax for y in adj[x] if y in a}
    assert feet==set(a)
    # Determine the exact girth up through ten by breadth-first trees.
    best=11
    for root in range(len(adj)):
        dist={root:0}
        parent={root:None}
        queue=deque([root])
        while queue:
            u=queue.popleft()
            if 2*dist[u]>=best:
                continue
            for v in adj[u]:
                if v not in dist:
                    dist[v]=dist[u]+1
                    parent[v]=u
                    queue.append(v)
                elif parent[u]!=v and parent[v]!=u:
                    best=min(best,dist[u]+dist[v]+1)
    assert best==10
    print(json.dumps(dict(order=len(adj),edges=sum(map(len,adj))//2,
          degrees=dict(Counter(map(len,adj))),girth=best,span=len(p)-1,
          component_feet=len(feet),verified_dyadic=cycle)))

if __name__=='__main__':
    main()

