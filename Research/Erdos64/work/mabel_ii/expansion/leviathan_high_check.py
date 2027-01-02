"""Small exact controls for keeping every contact and the high price band."""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx


rng=Random(864064)
counts=Counter()


def allproper(G, labels):
    labels=set(labels)
    for x,y in combinations(sorted(labels),2):
        for P in nx.all_simple_paths(G.subgraph((set(G)-labels)|{x,y}),x,y):
            if len(P)>2:
                yield P


def split_case(G, labels, a, b):
    ordinary=set(G)-set(labels)
    paths=list(allproper(G,labels))
    assert paths and all(len(P)-1<=a or len(P)-1>=b for P in paths)
    high=min((P for P in paths if len(P)-1>=b),key=len)
    F=nx.Graph()
    F.add_nodes_from(labels)
    for P in paths:
        if len(P)-1<=a:
            nx.add_path(F,P)
    middle=high[(len(high)-1)//2]
    assert middle not in F
    counts["uncovered high midpoints"]+=1
    # The common low approach, if it exists at all, uses no other old label.
    for U in nx.connected_components(G.subgraph(ordinary-set(F))):
        Y=set(nx.node_boundary(G,U))
        if middle in U:
            assert len(Y)>=2
        if len(Y)<2:
            continue
        assert Y<=set(F)
        def approaches(c):
            if c in labels:
                return [[c]]
            return [P for x in labels for P in nx.all_simple_paths(
                F.subgraph((set(F)-set(labels))|{x}),c,x,cutoff=2*a)]
        for c,d in combinations(sorted(Y),2):
            A,B=next((p,q) for p,q in product(approaches(c),approaches(d))
                     if not set(p)&set(q) and len(p)+len(q)-2<=2*a)
            counts["distinct terminal links"]+=1
            assert len(U)<len(ordinary) or not set(F)&ordinary
            for C in nx.all_simple_paths(G.subgraph(U|{c,d}),c,d):
                if len(C)<=2:
                    continue
                witness=A[::-1]+C[1:]+B[1:]
                assert nx.is_simple_path(G,witness)
                assert not(set(labels)&set(witness[1:-1]))
                assert len(C)-1>=b-2*a and len(witness)-1>=b
                counts["high lifts"]+=1
            for j in range(4):
                E=list(range(10000+10*j,10000+10*j+j+1))
                bank=[A[-1]]+E+[B[-1]]
                full=A+E+B[::-1]
                X=G.copy()
                nx.add_path(X,bank)
                assert nx.is_simple_path(X,full) and not U&set(full)
                assert len(full)-len(bank)==len(A)+len(B)-2
                counts["simultaneous low deletion banks"]+=1


def sparse_holes():
    for i in range(160):
        q=rng.randint(2,6)
        a=2*q+1
        b=6*a+7
        G=nx.path_graph(q)
        labels=list(range(100,100+q))
        for x,y in enumerate(labels):
            G.add_edge(x,y)
            if rng.randrange(2):
                G.add_edge(rng.randrange(q),y)
        if i%3==0:
            left,right=rng.sample(labels,2)
        elif i%3==1:
            left,right=rng.sample(range(q),2)
        else:
            left,right=rng.randrange(q),200
            labels.append(right)
        for j in range(1+i%2):
            nx.add_path(G,[left]+list(range(300+j*200,300+j*200+b+j*19))+[right])
        if i%4==0:
            G.add_edge(300+b//2,1000)
            nx.add_path(G,[1000]+list(range(1001,1001+b))+[labels[-1]])
        split_case(G,labels,a,b)


def bank_routes():
    for d in range(3,34):
        Q=list(range(d+1))
        old=[0,d,d+1,d+2]
        M=Q+old[2:]
        for x,y in combinations(M,2):
            if x in old and y in old:
                A,B=[x],[y]
            elif x in old:
                A=[x]
                B=Q[:y+1] if x!=0 else list(reversed(Q[y:]))
            elif y in old:
                A=list(reversed(Q[:x+1])) if y!=0 else Q[x:]
                B=[y]
            else:
                A,B=list(reversed(Q[:x+1])),list(reversed(Q[y:]))
            assert A[-1] in old and B[0] in old and A[-1]!=B[0]
            W=set()
            for l in range(2,8):
                # Test exterior paths also visiting the other old labels.
                spare=[u for u in old if u not in (A[-1],B[0])]
                F=spare[:l-1]+list(range(100,100+max(0,l-1-len(spare))))
                assert len(F)==l-1
                P=A+F+B
                G=nx.path_graph(Q)
                nx.add_path(G,[A[-1]]+F+[B[0]])
                assert P[0]==x and P[-1]==y
                assert nx.is_simple_path(G,P)
                W.add(len(P)-1)
            assert max(W)-min(W)==5 and min(W)<=2+d
            counts["one path all-pair banks"]+=1


if __name__=="__main__":
    sparse_holes()
    bank_routes()
    for name,k in sorted(counts.items()):
        print(name,k)
    print("PASS. Physical lifts, order losses and widths only.")
