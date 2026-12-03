"""Construct and verify the common-power barrier for bounded cubic four-poles."""
from collections import Counter,deque
from itertools import combinations
import sys


def new_vertex(g):
    g.append(set())
    return len(g)-1


def edge(g,a,b):
    assert a!=b and b not in g[a]
    g[a].add(b);g[b].add(a)


def path(g,a,b):
    parent={a:None}
    q=deque([a])
    while q:
        v=q.popleft()
        if v==b:break
        for w in g[v]:
            if w not in parent:parent[w]=v;q.append(w)
    seq=[b]
    while seq[-1]!=a:seq.append(parent[seq[-1]])
    return list(reversed(seq))


def host(M,girth=3):
    assert M>=1 and girth>=3
    short_arc=girth//2
    tree=[set()];leaves={}
    for v in range(4):
        root=new_vertex(tree);deep=new_vertex(tree)
        edge(tree,0,root);edge(tree,root,deep)
        for i,w in enumerate(j for j in range(4)if j!=v):
            leaf=new_vertex(tree);edge(tree,root if i==0 else deep,leaf)
            leaves[v,w]=leaf
    pairs=list(combinations(range(4),2))
    spans={p:path(tree,leaves[p],leaves[p[::-1]])for p in pairs}
    P=1
    bound=6*M+sum(len(s)-1 for s in spans.values())
    space=M+max(len(s)-1 for s in spans.values())+(M-1)*(short_arc+3)+6
    while P<=max(2*(bound+10),2*girth,space):P*=2
    g=[set(x) for x in tree];routes={}
    for p in pairs:
        treepath=spans[p];s=len(treepath)-1;base=P-M-s
        seq=[treepath[0]]+[new_vertex(g)for _ in range(base-1)]+[treepath[-1]]
        for a,b in zip(seq,seq[1:]):edge(g,a,b)
        detours={}
        for j in range(M-1):
            i=3+(short_arc+3)*j;last=i+short_arc
            assert last+2<len(seq)
            interior=[new_vertex(g) for _ in range(short_arc)]
            second=[seq[i],*interior,seq[last]]
            for a,b in zip(second,second[1:]):edge(g,a,b)
            detours[i]=(last,interior)
        routes[p]=(seq,detours)
    assert sum(len(r)==4 for r in g)==1 and len(g[0])==4
    assert min(map(len,g))==2
    return g,P,spans,routes


def host_route(g,spans,routes,p,shift,M):
    seq,detours=routes[p]
    selected=set(sorted(detours)[:M-shift])
    walk=[];i=0
    while i<len(seq):
        walk.append(seq[i])
        if i in selected:
            last,interior=detours[i];walk.extend(interior);i=last
        else:i+=1
    # Tree return, omitting the closing repeated vertex.
    walk+=spans[p][-2:0:-1]
    assert len(walk)==len(set(walk)) and 0 in walk
    assert all(walk[i-1] in g[v] for i,v in enumerate(walk))
    return walk


def direct_lengths(g):
    # Generic undirected simple-cycle DFS. Intended for small test instances.
    sys.setrecursionlimit(max(sys.getrecursionlimit(),2*len(g)))
    counts=Counter()
    for root in range(len(g)):
        seen={root}
        def visit(v,first):
            if len(seen)>=3 and root in g[v] and first<v:
                counts[len(seen)]+=1
            for w in g[v]:
                if w>root and w not in seen:
                    seen.add(w);visit(w,w if v==root else first);seen.remove(w)
        visit(root,None)
    return counts


def check_sockets(g):
    # Join an auxiliary vertex to every deficit. Its 3-connectivity checks
    # the residual component condition after any two original deletions,
    # and checks 2-connectivity of the original graph.
    aug=[r.copy()for r in g];apex=new_vertex(aug)
    for v,row in enumerate(g):
        if len(row)==2:edge(aug,apex,v)
    sys.setrecursionlimit(max(sys.getrecursionlimit(),2*len(aug)))
    for deleted in range(len(aug)):
        discovery={};low={}
        def visit(v,p):
            discovery[v]=low[v]=len(discovery);children=0
            for w in aug[v]:
                if w==deleted or w==p:continue
                if w in discovery:
                    low[v]=min(low[v],discovery[w]);continue
                children+=1;visit(w,v);low[v]=min(low[v],low[w])
                assert p is None or low[w]<discovery[v]
            assert p is not None or children<=1
        visit(0 if deleted!=0 else 1,None)
        assert len(discovery)==len(aug)-1


if __name__=='__main__':
    M=int(sys.argv[1]);girth=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 3
    g,P,spans,routes=host(M,girth)
    for p in spans:
        for shift in range(1,M+1):
            assert len(host_route(g,spans,routes,p,shift,M))==P-shift
    print('M',M,'target',P,'vertices',len(g),'degrees',dict(sorted(Counter(map(len,g)).items())),flush=True)
    if '--cycles' in sys.argv:
        counts=direct_lengths(g)
        assert min(counts)>=girth and all(x&(x-1)for x in counts)
        print('direct simple-cycle counts',dict(sorted(counts.items())),flush=True)
    if '--sockets' in sys.argv:
        check_sockets(g);print('verified 3-connectivity after joining all deficits to an apex',flush=True)
