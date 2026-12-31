"""Small controls on the three-chamber geometry.
The graph atlas supplies T only. Chambers are represented by trivalent
vertices and proper turns use only their two terminal edges. The extremal
and sparse-count arguments in the note are not computational assertions.
Run with Python 3 and networkx.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random
import networkx as nx

def three_connected(A):
    n=len(A)
    if min(map(int.bit_count,A))<3:return False
    mask=(1<<n)-1
    for i,j in combinations(range(n),2):
        todo=mask ^ (1<<i) ^ (1<<j)
        front=todo & -todo
        while front:
            todo^=front
            more=0
            while front:
                bit=front & -front
                more|=A[bit.bit_length()-1]
                front^=bit
            front=more & todo
        if todo:return False
    return True

def control(T,e,xx,pairs):
    n=len(T)
    a,b=e
    y,z=n,n+1
    A=[0]*(n+5)
    def add(u,v):
        A[u]|=1<<v
        A[v]|=1<<u
    for u,v in T.edges():add(u,v)
    for i,x in enumerate(xx,n+2):
        add(x,i);add(y,i);add(z,i)
    for u,p in enumerate(pairs):
        if p&1:add(u,y)
        if p&2:add(u,z)
    if not three_connected(A):return None
    assert A[a].bit_count()==A[b].bit_count()==3
    A[a]^=1<<b
    A[b]^=1<<a
    # Check both conclusions independently by enumerating e-cycles.
    def visit(x,m,left,y_used):
        if x==b:
            return (1 if left>=2 else 0) | (2 if y_used>=2 else 0)
        ans=0
        nxt=A[x]&~m
        while nxt:
            k=nxt & -nxt
            nxt^=k
            v=k.bit_length()-1
            # Every chamber used on an e-cycle has exactly one traversal.
            w=max(v,x)
            l=min(v,x)
            ans|=visit(v,m|k,left+(w>=n+2 and l<n),y_used+(w>=n+2 and l==y))
            if ans==3:break
        return ans
    assert visit(a,1<<a,0,0)==3,(list(T.edges()),e,xx,pairs)
    projections=[]
    B=next(s for s in nx.biconnected_components(T) if a in s and b in s)
    for u in xx:
        path=nx.shortest_path(T,u,a)
        projections.append(next(v for v in path if v in B))
    if len(set(projections))>1:return 'split'
    j=projections[0]
    if j not in e:return 'gate'
    for C in nx.connected_components(nx.restricted_view(T,[j],[])):
        if sum(x in C for x in xx)>=2:
            C1=C|{j}
            h=sum(v in C for v in T.neighbors(j))
            if h==1:return 'bridge'
            child=next(s for s in nx.biconnected_components(T.subgraph(C1)) if j in s)
            uu=[next(q for q in nx.shortest_path(T,x,j) if q in child) for x in xx]
            if len(set(uu))<3:return 'child gate'
            return 'child linkage'
    raise AssertionError((list(T.edges()),e,xx,pairs))

def run():
    rng=Random(3173442)
    stats=Counter()
    for T in nx.graph_atlas_g():
        n=len(T)
        if not 2<=n<=5 or not nx.is_connected(T):continue
        for e in T.edges():
            for xx in combinations_with_replacement(range(n),3):
                options=[]
                for u in range(n):
                    d=T.degree[u]+xx.count(u)
                    options.append([p for p in range(4) if (d+p.bit_count()==3 if u in e else d+p.bit_count()>=3)])
                if not all(options):continue
                for p in product(*options):
                    if n==5 and rng.randrange(8):continue
                    case=control(T,e,xx,p)
                    if case:stats[case]+=1
    T=nx.Graph([(0,1),(1,2),(2,3),(3,0),(0,4)])
    key=control(T,(0,4),(1,2,3),(0,0,0,0,3))
    assert key=='child linkage'
    for case in sorted(stats):print(case,stats[case])
    print('Accepted graph tests, excluding forced example',sum(stats.values()))
    print('Explicit marker-bridge child-linkage example passed')
    print('Both turn-pair conclusions passed')
if __name__=='__main__':run()
