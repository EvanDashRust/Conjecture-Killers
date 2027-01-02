"""Geometric and arithmetic controls for the simultaneous cut arguments."""
from collections import Counter
from fractions import Fraction
from itertools import product
import random
import networkx as nx

rng=random.Random(793)
C=Counter()


def parameters():
    for _ in range(2200):
        gamma=Fraction(rng.randint(1,100),100)
        xi=gamma*Fraction(rng.randint(1,99),100)
        rho=Fraction(rng.randint(1,100),100)
        R=rng.randint(1,50)
        b=xi*rho/1000
        nu=xi*rho/(100*R)
        c=rng.randint(1,10**9)
        upper=min(b/100,xi*rho/(1000*(1+c)))
        loss=(1+gamma)*10*b+nu*R+c*upper/100
        assert loss<xi*rho/4
        theta=gamma*upper/10**6
        delta=upper/1000
        assert 3*theta<gamma*(delta-theta)
        assert upper/12-upper/100>upper/20>4*delta
        C["exact slack tests"]+=1
    for k in range(2,12):
        bins=[Fraction(1, (100*k)**j) for j in range(k+2)]
        for _ in range(80):
            counts=[rng.choice(bins)*rng.randrange(0,2*k) for _ in range(k)]
            gap=next(j for j in range(k+1) if
                all(not bins[j+1]<=x<bins[j] for x in counts))
            assert sum(x for x in counts if x<bins[gap])<=bins[gap]/100
            C["missed activation ranges"]+=1
    for _ in range(700):
        d=rng.randint(8,10**8)
        K=rng.randint(1,500)
        j=(K*d).bit_length()
        tail=Fraction(K,2**j)
        lhs=sum(min(Fraction(1,d), Fraction(K,2**k)) for k in range(1,j+1))+tail
        assert lhs<=Fraction(j+2,d)
        C["dyadic weight sums"]+=1


def conflicts():
    for _ in range(300):
        n=rng.randint(15,60)
        G=nx.path_graph(n)
        for _ in range(3):
            G.add_edge(*rng.sample(range(n),2))
        def testset():
            cuts=set(rng.sample(range(n),n//4))
            parts=list(map(set,nx.connected_components(G.subgraph(set(G)-cuts))))
            bound=max(len(set(nx.node_boundary(G,U))) for U in parts)
            return parts,bound
        A,a=testset()
        B,b=testset()
        count=sum(bool(X&Y) for X,Y in product(A,B))
        assert count<=(a+1)*len(A)+(b+1)*len(B)
        C["support conflict bounds"]+=1


def alternatives(G,a,b):
    A=rng.randint(2,4)
    parts=[]
    for j in (A,A+1,A+2):
        m=max(G)+1
        p=[a,*range(m,m+j-1),b]
        nx.add_path(G,p)
        parts.append(p)
    return parts


def loop_erase(seq):
    p=[]
    for v in seq:
        if v in p:
            p=p[:p.index(v)+1]
        else:
            p.append(v)
    return p


def connect(s,t,G):
    if s==t:
        return [s]
    return nx.shortest_path(G,s,t)


def boundaries():
    for _ in range(400):
        n=rng.randrange(20,41)
        G=nx.path_graph(n)
        rails=set(range(n))
        L,R=n,n+1
        G.add_nodes_from([L,R])
        # True endpoints L,R on different classes. The two active bases
        # can coincide or lie on the retained middle segment.
        a,b=(rng.randrange(1,n-1) for _ in range(2))
        if rng.random()<.2:
            b=a
        left=alternatives(G,L,a)
        right=alternatives(G,b,R)
        i,j=sorted(rng.sample(range(1,n-1),2))
        active=set(range(i,j+1))
        # An interval available on each edge of the retained middle.
        for pos in range(i,j):
            q=max(G)+1
            nx.add_path(G,[pos,q,pos+1])
            active.add(q)
        def pre(start,end):
            x=connect(start,end,G.subgraph(rails))
            raw=[]
            for v in x:
                if raw and rng.random()<.4:
                    raw.extend([v,raw[-1]])
                raw.append(v)
            x=loop_erase(raw)
            stop=next(k for k,v in enumerate(x) if v in active)
            return x[:stop+1]
        A=pre(a,i)
        B=pre(b,j)
        if set(A)&set(B):
            J=nx.Graph()
            nx.add_path(J,A)
            nx.add_path(J,B)
            middle=[connect(a,b,J)]
            C["direct joins at shared access"]+=1
        else:
            first,last=A[-1],B[-1]
            basic=connect(first,last,G.subgraph(rails))
            assert set(basic)<=active
            long=[]
            for u,v in zip(basic,basic[1:]):
                long.extend([u,*sorted((set(G[u])&set(G[v])&active)-rails)])
            long.append(last)
            middle=[A[:-1]+M+B[-2::-1] for M in (basic,long)]
            C["disjoint access joins"]+=1
        for P,Q,T in product(left,middle,right):
            route=P[:-1]+Q+T[1:]
            assert nx.is_simple_path(G,route)
            assert route[0]==L and route[-1]==R
            assert len(route)-1==(len(P)-1)+(len(Q)-1)+(len(T)-1)
            C["independently realized transverse prices"]+=1


if __name__=="__main__":
    parameters()
    conflicts()
    boundaries()
    for k in sorted(C):
        print(k,C[k])
    print("All checks passed")
