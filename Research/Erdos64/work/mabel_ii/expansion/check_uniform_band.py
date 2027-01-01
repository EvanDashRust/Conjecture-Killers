"""Small controls for four_ninths.md, long_links.md and phase_route.md.

The fixtures test local geometric or arithmetic operations. They are not
purported examples avoiding dyadic cycles.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
import networkx as nx

stats=Counter()


def scales():
    for i in range(1,139):
        gamma=F(1,4)+F(i,560)
        assert F(2,5)<1/(2+gamma)<F(4,9)
        for j in range(1,10):
            theta=F(1,4)+F(j,10)*(gamma-F(1,4))
            c=((1-2*theta)+F(1,2))/2
            y=theta
            assert 1-2*theta<c<F(1,2)
            assert theta/(1-c)>F(1,2) and gamma>theta
            steps=0
            while y<=F(1,2):
                x=c*y
                assert 0<2*x<y and 1+gamma>3*x
                low=max(1-y,x)
                high=1+gamma+y-3*x-theta
                assert low<high
                b=(low+high)/2
                eps=min(F(1,20),(b-low)/(2*b),(high-b)/(2*b))
                assert b*(1-eps/20)>1-y and x<b and b*(1+eps)<high
                assert 4*eps/20<eps and y<theta+x
                steps+=1
                y=theta+x
                stats["chain requests"]+=1
            while True:
                steps+=1
                stats["aggregate requests"]+=1
                x=y-theta/2
                if x+theta==1:
                    x=(x+y)/2
                assert 0<x<y<1 and x+theta>y
                b=F(1,2)
                eps=min(F(1,20),y-b)
                assert b*(1+eps)<y and b*(1-eps/20)>1-y
                if x+theta>1:
                    assert 1-x<theta
                    break
                y=x+theta
            stats["scale ladders"]+=1
            stats["longest ladder"]=max(stats["longest ladder"],steps)


def shared_poles():
    for m in (3,5,11):
        G=nx.Graph()
        Y={"hub","outside"}|{("end",j) for j in range(m)}
        G.add_nodes_from(Y)
        transits=[]
        for j in range(m):
            l=5+j%5
            path=[(j,s) for s in range(l+1)]
            nx.add_path(G,["hub",*path,("end",j)])
            # Each binary change has a private body, one additional site.
            for a,b in zip(path,path[1:]):
                w=("arm",*a)
                nx.add_path(G,[a,w,b])
                G.add_edge(w,"outside")
            transits.append(path)
        U=G.subgraph(set(G)-Y)
        assert len(Y)==m+2 and len(list(nx.connected_components(U)))==m
        assert all(G.degree(x)>=3 for x in U)
        assert sum(U.degree(x)<3 for x in U)>=sum(len(p) for p in transits)
        for j,p in enumerate(transits):
            V=set(nx.node_connected_component(U,p[0]))
            W=G.subgraph(V|{"hub",("end",j)})
            assert nx.shortest_path_length(W,"hub",("end",j))==len(p)+1
            menus=[]
            exact={len(a)-1 for a in nx.all_simple_paths(W,"hub",("end",j))}
            for i in range(0,len(p)-1,3):
                group=p[i:i+4]
                S=set(group)|{("arm",*v) for v in group[:-1]}
                menus.append(list(nx.all_simple_paths(U.subgraph(S),group[0],group[-1])))
            attained=set()
            for visits in product(*menus):
                seq=["hub",p[0]]
                for turn in visits:
                    assert seq[-1]==turn[0]
                    seq+=turn[1:]
                seq.append(("end",j))
                assert nx.is_simple_path(W,seq)
                attained.add(len(seq)-1)
                stats["true pole paths"]+=1
            assert attained==exact
            assert len(attained)-1>=sum(len({len(s) for s in opts})-1 for opts in menus)
            stats["link interiors"]+=1
            for l in range(2,7):
                for f in range(1,2*l+1):
                    if all(not f<=2*abs(a-b)<=2*l for a,b in combinations(attained,2)):
                        assert len(attained)<=((max(attained)+l-1)//l)*((f+1)//2)
                    stats["price partitions"]+=1
        stats["shared-pole families"]+=1


def price_bound():
    # Exhaust all nonempty sets and every short doubled-difference threshold.
    for mask in range(1,2**10):
        S=[i+1 for i in range(10) if mask>>i&1]
        for B in range(2,16):
            l=B//2
            d=max([2*(b-a) for a,b in combinations(S,2) if 2*(b-a)<=B]+[0])
            for A in range(d+1,B+1):
                assert len(S)<=((max(S)+l-1)//l)*((A+1)//2)
                stats["avoiding menus"]+=1


def phase():
    # Validate actual circle replacements. Circle arcs are stored by length.
    Q=10**12
    D=10**6
    e=10**8
    eta=10**6
    def f(x):return min(x%(Q//2),(-x)%(Q//2))
    def dist(x,y):return min((x-y)%Q,(y-x)%Q)
    def test_cycle(pairs,kept):
        G=nx.Graph()
        for a,b in pairs:
            x=("ear",a,b)
            nx.add_path(G,[a,x,b])
        G.add_edges_from(kept)
        assert nx.is_connected(G) and all(G.degree(v)==2 for v in G)
        price=len(pairs)+sum((b-a)%Q for a,b in kept)
        assert Q//2+10**7<=price<=Q-10**7
        for base in [Q,price]:
            for offset in range(-6,7):
                scale=F(Q+offset*eta,base*Q)
                assert any((Q+eta)*z*scale<=Q*p<=(2*Q-eta)*z*scale
                           for z in [Q,price] for p in [F(1,2),1,2,4])
                stats["paired windows"]+=1
        stats["circle replacements"]+=1

    for span in [e,Q//4,Q//2-e]:
        test_cycle([(0,span)],[(span,0)])
    for a,b in product([Q//32,Q//16],[3*Q//32,Q//8]):
        for sa,sb,ha,hb in product([-1,1],repeat=4):
            for da,db in product([-e+1,0,e-1],repeat=2):
                x=(sa*a+(ha>0)*Q//2)%Q
                y=(sb*b+(hb>0)*Q//2)%Q
                u=(x+Q//2+da)%Q
                v=(y+Q//2+db)%Q
                s=min(dist(x,y),dist(x,(y+Q//2)%Q))
                assert f(x)==a and f(y)==b and Q//32<=s<=3*Q//16
                ends=sorted([x,u,y,v])
                assert (ends.index(u)-ends.index(x))%4==2
                gaps=list(zip(ends,ends[1:]+ends[:1]))
                kept=[(z,w) for z,w in gaps if (w-z)%Q>Q//4]
                assert len(kept)==2
                test_cycle([(x,u),(y,v)],kept)
                stats["interlacing tests"]+=1

    step=e//2
    P=list(range(0,Q//4+1,step))
    assert len(P)-1<=D and P[-1]==Q//4
    starts=[i for i,x in enumerate(P) if Q//32<=f(x)<=Q//16]
    chosen=[]
    for i in starts:
        if chosen and P[i]<=chosen[-1][1]:continue
        chosen.append((P[i],P[i+1]))
        if len(chosen)*step>=Q//500:break
    assert Q//500<=len(chosen)*step<=Q//500+e
    kept=[(b,c) for (_,b),(c,_) in zip(chosen,chosen[1:]+chosen[:1])]
    test_cycle(chosen,kept)
    stats["small ears on one cycle"]=len(chosen)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    scales()
    shared_poles()
    price_bound()
    phase()
    for k,v in sorted(stats.items()):print(k,v)
    print("PASS")
