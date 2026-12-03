"""Exact cycle signatures for the checkpoint's 22-branch G78 maximum-cut kernel.

Fundamental binary cycle coordinates work for loops and distinct parallel links.
The independent physical expansion checks the original simple graph edge by edge.
"""
from collections import Counter, defaultdict
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRANCHES = {2,6,7,9,10,15,19,21,22,25,32,34,35,37,38,46,47,48,64,65,68,73}
X = {2,3,5,6,7,9,10,15,18,19,20,21,22,25,32,33,34,35,37,38,46,47,48,49,50,53,56,57,58,59,64,65,68,71,72,73,74}


def unpack_graph6(data):
    s = [ord(c)-63 for c in data.strip()]
    if s[0] == 63:
        n = 4096*s[1]+64*s[2]+s[3]
        s = s[4:]
    else:
        n,s = s[0],s[1:]
    adj = [set() for _ in range(n)]
    bit = 0
    for j in range(n):
        for i in range(j):
            if (s[bit//6] >> (5-bit%6)) & 1:
                adj[i].add(j)
                adj[j].add(i)
            bit+=1
    return adj


def routing(adj, side, selected):
    other=set(range(len(adj)))-side
    routes=[]
    long=set()
    for v in sorted(selected):
        assert (adj[v]&side) <= selected
        for u in adj[v]&side:
            if v<u:
                routes.append((v,u))
    for v in sorted(other):
        for u in adj[v]&other:
            if u>v and len(adj[v]&selected)%2:
                (a,),(b,)=adj[v]&selected,adj[u]&selected
                routes.append((a,v,u,b))
                long.update((v,u))
    for v in sorted(other-long):
        active=sorted(adj[v]&selected)
        if active:
            a,b=active
            routes.append((a,v,b))
    return routes


def signatures(routes):
    tree=defaultdict(list)
    parent={v:v for e in routes for v in (e[0], e[-1])}
    def root(a):
        while parent[a]!=a:
            a=parent[a]
        return a
    sig=[0]*len(routes)
    chords=[]
    for j,p in enumerate(routes):
        a,b=p[0],p[-1]
        if root(a)==root(b):
            chords.append((a,b,j))
        else:
            parent[root(a)]=root(b)
            tree[a].append((b,j))
            tree[b].append((a,j))
    for k,(a,b,j) in enumerate(chords):
        todo=[(a,[])]; seen={a}
        while todo:
            v,path=todo.pop()
            if v==b:
                for e in path+[j]:
                    sig[e]|=1<<k
                break
            for w,e in tree[v]:
                if w not in seen:
                    seen.add(w)
                    todo.append((w,path+[e]))
    return sig


def cycles(routes):
    graph=defaultdict(list)
    for j,p in enumerate(routes):
        graph[p[0]].append((j,p))
        graph[p[-1]].append((j,p[::-1]))
    for root in sorted(graph):
        def walk(v,seen,paths,used):
            for e,p in graph[v]:
                if e in used:
                    continue
                w=p[-1]
                if w==root:
                    if (paths and paths[0][0]<e) or (not paths and p<=p[::-1]):
                        yield paths+[(e,p)]
                elif w>root and w not in seen:
                    yield from walk(w,seen|{w},paths+[(e,p)],used|{e})
        yield from walk(root,{root},[],set())


def dyadic(n):
    return n>=4 and not n&(n-1)


def main():
    source=(HERE.parent/'parity'/'exoo_g78_correct.g6').read_text()
    adj=unpack_graph6(source)
    routes=routing(adj,X,BRANCHES)
    assert all(len(e)<=4 and all(b in adj[a] for a,b in zip(e,e[1:])) for e in routes)
    inside=[v for e in routes for v in e[1:-1]]
    assert len(inside)==len(set(inside)) and BRANCHES.isdisjoint(inside)
    sig=signatures(routes)
    classes=defaultdict(list)
    for j,k in enumerate(sig):
        classes[k].append(j)
    bad={k:sum(len(routes[j])-3 for j in ids) for k,ids in classes.items()
         if k and sum(len(routes[j])-3 for j in ids)}
    total=Counter(); witness={}
    for cycle in cycles(routes):
        p=sum((list(r[:-1]) for _,r in cycle),[])
        assert len(p)==len(set(p)) and all(v in adj[u] for u,v in zip(p,p[1:]+p[:1]))
        s=len(cycle); w=len(p)
        total[s,w]+=1
        if dyadic(s):
            status='dyadic' if dyadic(w) else 'miss'
            witness.setdefault((s,status), (w,p))
    print('G78',len(BRANCHES),'branches',len(routes),'routes; sizes',dict(Counter(len(r)-1 for r in routes)))
    print('nonbridge series classes',len(classes)-int(0 in classes),'nonzero deviation sums',sorted(bad.values()))
    print('all physical weights by ordinary dyadic length',[(s,sorted((w,c) for (k,w),c in total.items() if k==s)) for s in sorted({k for k,w in total if dyadic(k)})])
    print('all cycles',sum(total.values()),'all-even doubling',all(w==2*s for s,w in total if s%2==0))
    obj={'source_graph6':source.strip(),'side':sorted(X),'branches':sorted(BRANCHES),'routes':routes,
         'series_signatures':sig,'counts':{f'{s},{w}':c for (s,w),c in sorted(total.items())},
         'physical_examples':{f'{s}_{kind}':p for (s,kind),(w,p) in witness.items()}}
    (HERE/'weighted_g78.json').write_text(json.dumps(obj,indent=1)+'\n')


if __name__=='__main__':
    main()
