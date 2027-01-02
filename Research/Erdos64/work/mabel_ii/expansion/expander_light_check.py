"""Logical three-contact tests, omission control and threshold budgets."""
from itertools import combinations
from math import log,sqrt,ceil
import networkx as nx


def pieces():
    count = small = tight = 0
    examples=[]
    for G in nx.graph_atlas_g():
        if len(G)<4 or len(G)>7 or min(dict(G.degree()).values())<3:
            continue
        if nx.node_connectivity(G)<3:
            continue
        for x,y in combinations(G,2):
            B=set(G[x])-{y}
            C=set(G[y])-{x}
            for v in sorted(B&C):
                if not G.has_edge(x,y) or len(B)!=2 or len(C)!=2:
                    continue
                U=set(G)-{v,x,y}
                if not nx.is_connected(G.subgraph(U)):
                    continue
                R=G.copy()
                R.remove_edges_from(combinations((v,x,y),2))
                def paths(a,b):
                    return list(nx.all_simple_paths(R,a,b))
                L=max(len(P)-1 for a,b in combinations(R,2) for P in paths(a,b))
                s={v,x,y}
                Q=max(len(P)-1 for a,b in combinations(s,2)
                      for P in paths(a,b) if s.isdisjoint(P[1:-1]))
                assert 15*Q>=2*L
                for a,b in ((x,y),(y,x)):
                    W=max(len(P)-1 for t in U|{v} for P in paths(a,t) if b not in P)
                    assert 2*W>=L-2
                count+=1
                small += Q<L
                tight += Q*2<=L
                if len(U)>=3 and len(examples)<8:
                    examples.append((R,v,x,y,U))
    return (count,small,tight),examples

def splices(examples):
    count=0
    for a in range(len(examples)):
        H=nx.cycle_graph(8)
        X,Y=99,100
        layers=[]
        values=[]
        for i,v in enumerate((4,6,0,2)):
            R,u,x,y,U = examples[(a+i)%len(examples)]
            T = nx.relabel_nodes(R,{x:X,y:Y,u:v,**{j:(i,j) for j in U}})
            H=nx.compose(H,T)
            layers.append((T,v))
            values.append(max(len(P)-1 for j,k in combinations(T,2)
                              for P in nx.all_simple_paths(T,j,k)))
        def longest(T,s,t):
            return max(nx.all_simple_paths(T,s,t),key=len)
        def free(T,s,t):
            return max((P for j in T if j not in {s,t} for P in nx.all_simple_paths(T,s,j)
                        if t not in P),key=len)
        left = free(layers[0][0],X,Y)[::-1]
        right = free(layers[1][0],Y,X)
        A,c = layers[2]
        B,d = layers[3]
        for j,k in ((X,Y),(X,c),(Y,c)):
            mid=max((P for P in nx.all_simple_paths(A,j,k)
                     if not ({X,Y,c}&set(P[1:-1]))),key=len)
            if k==c:
                other = Y if j==X else X
                mid += [1,d]+longest(B,d,other)[1:]
            if j==Y:
                mid.reverse()
            route=left+mid[1:]+right[1:]
            assert nx.is_simple_path(H,route)
            count+=1
    return count


def losses():
    tests=0
    for T in nx.graph_atlas_g():
        if not (4<=len(T)<=6 and min(dict(T.degree()).values())>=3):
            continue
        if nx.node_connectivity(T)<3:
            continue
        for edges in combinations(T.edges,2):
            G=T.copy()
            G.remove_edges_from(edges)
            B=set().union(*edges)
            assert len(list(nx.biconnected_components(G)))<=6*len(B)
            tests+=1
    return tests

def ratios():
    tests=0
    for s in (1,40,2**12,2**24):
        for j in range(5,40):
            L=2**j
            assert (19*L/20)*(1+2/15)-2>L
            a,b=log(5+s+L+log(2+L)),L
            total=0
            while b>=30 and b>a:
                r=ceil(sqrt(b*a))+3
                total+=(1+b/r)*a+r
                b=int(.95*b)
            assert total<=200*sqrt(L*a)
            tests+=1
    return tests


if __name__=="__main__":
    stats,examples=pieces()
    print("three-contact cases, passage below free length, at most half",*stats)
    print("four-side splices with distinct entrances",splices(examples))
    print("omitted edge pairs",losses())
    print("rounding and geometric budgets",ratios())
