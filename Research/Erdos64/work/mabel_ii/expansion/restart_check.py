"""Deterministic controls on local comparisons and restart geometry."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx


rng=Random(2027010264)
C=Counter()


def choose_schedule():
    for _ in range(600):
        h=rng.randint(2,16)
        J=10**7*(h+1)
        t=rng.randrange(10,1000)
        S=10**14*t*J**(4*h+3)
        r=S*J**(rng.randint(2,10)*h)
        cap=400*J**(4*h)
        D=[]
        for depth in range(h):
            if rng.randrange(4)==0:
                D.append((rng.randint(t,S-1),None))
                continue
            M=S<<rng.randint(0,(r//S).bit_length()-1)
            valid=[]
            for j in range(h+1):
                H=M//(200*J**(4*j))
                if all(max(H,P)>=J*min(H,P) for _,P in D if P):
                    valid.append(H)
            H=rng.choice(valid)
            assert M<=cap*H and 100*H<=M
            l=rng.randrange(M,2*M)
            D.append((l,H))
            C["online displacement choices"]+=1
        C["scale reversals"]+=sum(1 for (a,x),(b,y) in zip(D,D[1:]) if x and y and a>b)
        for i,j in combinations(range(h+1),2):
            costs=[(2*H if H else t) for l,H in D[i:j]]
            total=sum(costs)
            H=max((H or 0 for _,H in D[i:j]),default=0)
            if H:
                assert total-2*H<F(H,1000)
                assert F(H,100)-2*F(H,1000)>10*t
                C["largest displacement separations"]+=1
            else:
                assert total<=h*t
        for j in range(1,h+1):
            for install in (True,False):
                l,H=D[j-1]
                if install and not H:
                    continue
                initial=S+l if install else S
                U=initial
                scan=[(0,r)]+D[:j-int(install)]
                for e,H0 in reversed(scan):
                    if H0 and H0>=10**7*U:
                        m=1<<(8*U-1).bit_length()
                        assert 8*U<=m<16*U and m*10**4<=H0
                        C["earlier bands paid"]+=1
                        break
                    if not H0:
                        assert e<S
                    else:
                        assert e<=2*10**7*cap*U
                    U+=e
                else:
                    assert r<10**7*U
                    C["whole root payments"]+=1
                assert U<=initial*(1+2*10**7*cap)**h
                C["bounded growth checks"]+=1


def exponent_test():
    for target in (2,3,4,5,8,16,32,64,128):
        a=F(1)-F(1,2*target)
        th=(1+a)/2
        g=(1-th)*F(3,2)
        u=g+th-1
        be=(u+1-th)/2
        w=(u+min(be,g-be))/2
        b=(1+w/be)/2
        nu=be-w/b
        h=2+int(2*target/nu)
        e=(w-u)/(2*(h+3))
        assert u+(h+3)*e < w < min(be,g-be)
        assert nu>0 and be+(h-1)*nu/2>target
        assert 1-th<g<2*(1-th)
        assert u<be<1-th and 0<a<th<1
        ell=1
        while th*(1-F(1,2**ell))<=a:
            ell+=1
        q=F(1)
        stages=0
        while q<target:
            Q=1+q/(2-a)
            assert Q>q
            q=Q
            stages+=1
            C["fixed rank increases"]+=1
        assert stages<4*target
        C["rational exponent targets"]+=1


def costed(G,P):
    return sum(G[a][b]["weight"] for a,b in zip(P,P[1:]))


def middle_control():
    # Every weighted edge is a private chain of that integral length.
    # Only the displayed coordinates have possible outside incidences.
    t,H,L=3,40000,8000000
    c=[0,1,9,44,H//10,H//2,H,2*H,3*H,L//4,L//2,L-1,L]
    for trial in range(450):
        G=nx.Graph()
        edges=[]
        for i in range(2):
            for a,b in zip(c,c[1:]):
                edges.append(((i,a),(i,b),b-a))
            edges.append(((i,0),(i,-1),1))
        B0={(i,-1) for i in range(2)}|{(i,L) for i in range(2)}
        # Different contacts at the earlier base.
        old=sorted(B0)
        for a,b in zip(old,old[1:]):
            edges.append((a,b,2))
        G.add_weighted_edges_from(edges)
        if trial%3:
            G.add_edge((0,H),(1,2*H),weight=3)
        for _ in range(rng.randrange(5)):
            i,j=rng.sample([0,1],2)
            a,b=rng.sample(c[1:-1],2)
            if not G.has_edge((i,a),(j,b)):
                G.add_edge((i,a),(j,b),weight=rng.choice([1,H//100,L//3]))
        intact=[]
        for i in range(2):
            x=(i,0)
            base=B0|{x}
            lens=[]
            for y in B0:
                sub=G.subgraph((set(G)-base)|{x,y})
                lens.extend(costed(G,P) for P in nx.all_simple_paths(sub,x,y) if len(P)>2)
            assert L in lens
            intact.append(min(u for u in lens if u>=t)==L)
            if intact[-1]:
                for v in ((i,H),(i,2*H)):
                    D=nx.single_source_dijkstra_path_length(G,v)
                    assert min(D[b] for b in base)>H//2
                    for w in (w for w in G if w[0]==i and w[1]>=0):
                        if D[w]<=H//2:
                            assert abs(w[1]-v[1])<=D[w]
                    C["protected middle checks"]+=1
        off=G.subgraph(set(G)-B0)
        x,y=(0,0),(1,0)
        if nx.has_path(off,x,y) and nx.shortest_path_length(off,x,y,weight="weight")<=10*t:
            C["insufficient initial separation"]+=1
            continue
        if all(intact):
            for i in (0,1):
                j=1-i
                for u in ((i,H),(i,2*H)):
                    D=nx.single_source_dijkstra_path_length(G,u)
                    assert all(D[(j,v)]>H//100 for v in c if v<=2*H)
                    C["separated arm tests"]+=1
        elif trial%3:
            C["short connections ruled out by a smaller ear"]+=1
        if trial%3:
            assert not all(intact)


if __name__=="__main__":
    choose_schedule()
    exponent_test()
    middle_control()
    for key in ("protected middle checks","separated arm tests","short connections ruled out by a smaller ear"):
        assert C[key]>100
    for key,n in sorted(C.items()):
        print(key,n)
    print("PASS. Fixed scales, order of allowances, turns and exact prices.")
