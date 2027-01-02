"""Finite geometry and exact budgets for the connected-label restart."""
from collections import Counter
from fractions import Fraction as F
from random import Random
import networkx as nx

rng=Random(641092)
C=Counter()


def balls():
    # Each activation sits on a usable return, but after deleting its
    # prefix it needs a long bypass. The label set is a path.
    for j in range(1,12):
        m=20*(j+2)
        G=nx.path_graph(m)
        rail=list(range(m))
        Y=list(range(m,m+4))
        nx.add_path(G,Y)
        G.add_edge(rail[0],Y[0])
        G.add_edge(rail[-1],Y[-1])
        top=m+4
        tasks=[]
        for q in range(1,j+1):
            x=20*q
            a,c,u,v=range(top,top+4)
            top+=4
            G.add_edges_from([(x,a),(a,u),(u,c),(u,v),(v,c),(c,Y[q%4])])
            long=list(range(top,top+120))
            top+=120
            nx.add_path(G,[c]+long+[x+3])
            # Short label contacts enable the restart close to c.
            for p in range(0,120,3):
                G.add_edge(long[p],Y[(p+q)%4])
            tasks.append((x,a,c,u,v,long))
        off=G.subgraph(set(G)-set(Y))
        assert nx.shortest_path_length(off,0,m-1)==m-1
        seen=set()
        for x,a,c,u,v,long in tasks:
            for option in [[x,a,u,c]+long+[x+3],[x,a,u,v,c]+long+[x+3]]:
                assert nx.is_simple_path(off,option)
                assert set(option)&set(rail)=={x,x+3}
            H=G.subgraph(set(G)-set(Y+[a,u,v]))
            d=nx.single_source_shortest_path_length(H,c)
            assert min(d[t] for t in rail)==121
            B=set(t for t in d if d[t]<=24)
            assert not B&seen
            seen.update(B)
            Y2=set(Y+[a,u,v,c,x])
            assert nx.is_connected(G.subgraph(Y2))
            small=G.subgraph(set(G)-Y2)
            Q=nx.shortest_path(small,long[0],long[9])
            assert len(Q)==10 and all(set(G[z])&Y2 for z in (Q[0],Q[-1]))
            hood=set(nx.multi_source_dijkstra_path_length(small,Q,cutoff=9))
            assert hood<=B
            C['separate actual child balls']+=1
            C['disjoint ball pairs']+=q-1


def placement():
    for _ in range(5000):
        h=rng.randint(1,100)
        D=h*rng.randint(100000,10**6)
        t=rng.randrange(D//3,2*D//3)
        u=rng.randint(0,h)
        p=rng.randint(1,D//100)
        target=1<<((D//8-1).bit_length()-1)
        assert D//16<=target<D/8
        x=rng.randrange(-h,h+1)
        j=t-target+u+p+10*h+x
        f=rng.randint(0,h-1)
        e=rng.randint(1,h)
        loss=target-(t-j+u+p+e+f)
        assert 0<j<t-D//25
        assert 6*h<=loss<=12*h
        C['actual closure prices with moving other contact']+=1
        arc=1<<((D//4-1).bit_length()-1)
        b=rng.randint(1,D//60)
        j=t+arc-b-10*h+x
        assert t+D//12<j<D
        assert 6*h<=arc-(b+j-t+e+f)<=12*h
        C['reserve placements']+=1


def costs():
    for i in range(1,50):
        for j in range(1,50):
            a=F(i,50)
            rho=F(j,50)
            eps=F(rng.randint(1,999),1000)
            depth=4/(a*rho)
            t=-(-depth.numerator//depth.denominator)
            theta=min(rho/100,eps/(10*t),F(1,100*t))/2
            m=1-4*t*theta
            assert m>=1-eps and m>=F(9,10)
            assert a*rho*t/2>=2
            assert m*rho-theta>rho/2
            assert 2*theta<m-theta and m-2*theta>theta
            assert m-theta-2*theta>m-4*theta
            assert 2*theta<m/10
            C['exact depth and loss budgets']+=1


def differences():
    for _ in range(1000):
        k=rng.randint(1,20)
        d=rng.randint(1,120)
        a=[rng.randint(-d,d) for i in range(15)]
        b=[x+rng.randint(1,k) for x in a]
        # Find an actual collision, retaining the sign at the changed index.
        old={0:0}
        found=False
        for j,v in enumerate(a):
            nxt=dict(old)
            for s,q in old.items():
                if s+v in old:
                    bit=(1<<j)|q
                    other=old[s+v]
                    sign=[((bit>>p)&1)-((other>>p)&1) for p in range(j+1)]
                    assert sum(u*x for u,x in zip(sign,a))==0
                    a[j]=b[j]
                    gap=abs(sum(u*x for u,x in zip(sign,a)))
                    assert 1<=gap<=k
                    assert set(range(k+1))|set(range(gap,gap+k+1))==set(range(k+1+gap))
                    found=True
                    break
                nxt[s+v]=(1<<j)|q
            if found:
                break
            old=nxt
        assert found
        C['two-difference choices']+=1


if __name__=='__main__':
    balls()
    placement()
    costs()
    differences()
    for key in sorted(C):
        print(key,C[key])
