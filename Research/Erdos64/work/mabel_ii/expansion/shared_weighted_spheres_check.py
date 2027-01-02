"""Physical label extension, first-shortcut and exact weighted inequalities.
Requires NetworkX. Run with python -B shared_weighted_spheres_check.py.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random

import networkx as nx


rng = Random(20270107)
count = Counter()


def crossing_list(G, W, A, B):
    for a,b in product(A,B):
        yield from nx.all_simple_paths(G.subgraph(W|{a,b}),a,b)


def physical_trial(m,r,k):
    # Distances f,g below are relative to the two levels. Equal length
    # external approaches can be supplied at every label.
    boundary_left,boundary_right={0},{m}
    G=nx.path_graph(m+1)
    for j in range(k):
        length = (7+j)*m+1
        Q=[1]+[(j,a) for a in range(1,length)]+[m-1]
        nx.add_path(G,Q)
        x,y=("x",j),("y",j)
        G.add_edge(x,Q[m+3])
        G.add_edge(y,Q[-m-4])
        boundary_left.add(x)
        boundary_right.add(y)
        # Independent equal-layer incidences can produce a repeated label.
        if j%2:
            G.add_edge(x,Q[m+4])
            G.add_edge(y,Q[-m-5])
    A,B=boundary_left,boundary_right
    W=set(G)-A-B
    f=nx.multi_source_dijkstra_path_length(G,A,weight=lambda u,v,e:1)
    g=nx.multi_source_dijkstra_path_length(G,B,weight=lambda u,v,e:1)
    slack={a:g[a]-m for a in A}|{b:f[b]-m for b in B}
    assert min(slack.values())==0
    high={v for v in slack if slack[v]>m}
    assert len(high)==2*k
    P=list(crossing_list(G,W,A-high,B-high))
    assert all(m<=len(q)-1<=20*m for q in P)
    H=nx.Graph()
    for q in P:
        nx.add_path(H,q)
    Z=set(H)&W
    assert nx.is_connected(H.subgraph(Z))
    assert all(max(f[a],g[a])<=20*m for a in Z)
    marked={}
    for v in high:
        rev=nx.single_source_shortest_path(G.subgraph(W|{v}),v,cutoff=r)
        for a,route in rev.items():
            if a in Z:
                if a in marked:
                    assert (marked[a][-1] in A)==(v in A)
                marked[a]=route[::-1]
    assert set(range(1,m)).isdisjoint(marked)
    assert set().union(*[set(q[1:-1]) for q in P])&set(marked)
    K=set(nx.node_connected_component(H.subgraph(Z-marked.keys()),1))
    assert set(range(1,m))<=K
    R=nx.Graph()
    for a,b in H.edges:
        if a in K or b in K:
            R.add_edge(a,b)
    assert all(set(R[v])==set(H[v]) for v in K)
    L=set(R)-K
    assert L&set(marked)
    route={a:marked.get(a,[a]) for a in L}
    pi={a:T[-1] for a,T in route.items()}
    X={a for a in L if pi[a] in A}
    Y=L-X
    assert X and Y
    for a in L:
        assert set(route[a]).isdisjoint(K) and slack[pi[a]]<=21*m
        assert set(route[a][:-1])<=W and len(route[a])-1<=r
    for a,b in product(X,Y):
        assert set(route[a]).isdisjoint(route[b])
    for v in K:
        Q=next(q for q in P if v in q)
        for path in (Q[Q.index(v):],Q[:Q.index(v)+1][::-1]):
            i=next(i for i,w in enumerate(path) if w not in K)
            assert path[i] in L and nx.is_simple_path(R,path[:i+1])
            assert i<=20*m
            if path[i] in marked:
                count["old crossings cut at a new label"]+=1
    for Q in crossing_list(R,K,X,Y):
        x,y=Q[0],Q[-1]
        U=route[x][::-1]+Q[1:-1]+route[y]
        assert nx.is_simple_path(G,U)
        assert set(U[1:-1])<=W
        assert U[0] in A and U[-1] in B
        assert 0<=len(U)-len(Q)<=2*r
        s,t=slack[pi[x]],slack[pi[y]]
        assert len(U)-1>=m+max(s,t)
        wa,wb=11*m-s//2,11*m-t//2
        assert len(Q)-1+wa+wb>=23*m-2*r
        count["actual label lifts"]+=1
        if x in marked and y in marked:
            count["two moved labels"]+=1
    count["two-color open graphs"]+=1


def midpoint_test(p,a,Q,opposite):
    # Q ends in a new label unless it ends at an old one.
    R=nx.path_graph(p+1)
    nx.add_path(R,Q)
    assert nx.is_simple_path(R,Q)
    assert p>3*a and Q[0]==p//2 and len(Q)-1<=a//5
    hits=[i for i,w in enumerate(Q) if isinstance(w,int)]
    for i,j in zip(hits,hits[1:]):
        u,v=Q[i],Q[j]
        if j-i<abs(v-u):
            assert abs(u-p//2)<=a//5
            S=Q[i:j+1] if u<v else Q[i:j+1][::-1]
            t=list(range(min(u,v)))+S+list(range(max(u,v)+1,p+1))
            assert nx.is_simple_path(R,t) and a<len(t)-1<p
            count["first shortening before a distant hit"]+=1
            return
    assert all(abs(Q[i]-p//2)<=a//5 for i in hits)
    assert Q[-1] not in {0,p}
    i=hits[-1]
    v=Q[i]
    S=list(range(v+1)) if not opposite else list(range(p,v-1,-1))
    T=S+Q[i+1:]
    assert nx.is_simple_path(R,T) and a<len(T)-1<p
    count["opposite-end midpoint splices"]+=1


def arithmetic_trial():
    eta=F(1,rng.randint(20,400))
    slope=2+10*eta
    sigma=5*eta
    c0=F(1,10**7)
    rho=c0/10**4
    xi=c0/1000
    d=rng.randint(10**20,10**22)
    m=floor(rho*d)
    r=floor(eta*m/100)
    j=rng.randint(0,2)
    i=d//3+25*j*m
    l=d-i-m
    sx,sy=rng.randint(0,21*m),rng.randint(0,21*m)
    S=sx+sy
    assert 5*min(i-sx,l-sy)>=d
    assert max(i,l)+20*m+r<d-1
    weights=11*m-sx//2+11*m-sy//2
    assert m+max(sx,sy)-2*r+weights>=23*m-2*r
    p=ceil(slope*(23*m-2*r)-slope*weights-eta*m)
    assert (slope-2*eta)*m+slope*S/2<=p<=400*m
    for c in [1+c0,2,2+sigma,1+c0+F(rng.randrange(10000),10000)]:
        lower=ceil((1+xi)*(i-sx))+ceil((1+xi)*(l-sy))+400*m+S
        top=floor(c*(i-sx))+floor(c*(l-sy))+p+S
        assert lower<=floor((1+c0)*d)
        assert top>=(c+eta*rho/10)*d
        count["exact weighted amplifications"]+=1
    omega=slope-2
    zeta=F(1,17)
    theta=zeta*omega/100
    c=2+((slope+1)/(2*slope)-zeta)*omega
    bound=(slope-1+6*theta)*m
    assert (slope-2*theta-c)*m+(1+slope/2-c)*bound>=(slope*omega*zeta-5*theta)*m>0
    assert (slope+4*theta-1+theta+2*theta/100)*m<bound
    count["sharper slack budgets"]+=1


for m in [8,10,13,20,25,32,55]:
    for r in [1,2,3]:
        for k in range(1,5):
            physical_trial(m,r,k)
for _ in range(6000):
    a=5*rng.randint(4,25)
    p=rng.randint(3*a+1,12*a)
    Q=[p//2]
    for j in range(rng.randrange(a//5-1)):
        if rng.random()<0.5:
            t=rng.randint(1,p-1)
            if t not in Q:
                Q.append(t)
        else:
            Q.append(("v",j))
    Q.append(rng.choice([0,p,"label"]))
    midpoint_test(p,a,Q,rng.choice([0,1]))
    arithmetic_trial()
for key in sorted(count):
    print(key,count[key])
