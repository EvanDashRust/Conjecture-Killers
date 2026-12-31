"""Checks for concentrated_excess.md. Use Python with assertions enabled."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

R=Random(640049)
C=Counter()

def cost(E,w,r,a):return 100*E-98*w-49*r+149*a

def arithmetic():
    for N in range(3,2049):
        a=((N+3)//4)//2
        r=(N+2)//2
        top=cost(2,N-r,r,a)
        if N==3:assert cost(2,2,1,0)<0 and top>=0
        elif N==5:
            assert top>=0 and a==1 and r==3
            assert cost(2,3,2,1)<0 and cost(2,2,3,0)<0
        else:assert top<0
        if N>=6:
            r=2 if N==6 else N//2
            assert cost(2,N-2-r,r,N//8)<0
    assert 12*49>149
    S=[]
    for e in range(1,1025):
        u=cost(e+1,e,2*e,e//2)
        if u>=0:
            assert u<100
            S.append(e)
    assert S==[1,2,4]
    assert all(49*(3*p-6)>100+51*p/2 for p in range(4,1025))
    assert 98+49>100 and 6*49>249
    print('strings 3..2048, cycles 6..2048, parent costs and links',S)

def psi(j):return max(0,2-(j+1)//2)
def P(G,S):return sum(psi(k+(v in S)) for v,k in G.degree())

def copies(J,Y,p):
    F=nx.Graph()
    for i in range(p):
        F.add_edges_from(((i,x),(i,y)) for x,y in J.edges)
        for x,u in Y.items():F.add_edge((i,x),u)
    assert nx.is_biconnected(F)
    return F

def test(G):
    # Always choose at least two marks and try one common label
    # and a random surjection onto at least two labels.
    S=R.sample(sorted(G),R.randint(2,len(G)))
    edges=set()
    for x,y in combinations(S,2):
        for path in nx.all_simple_paths(G,x,y):
            edges.update(tuple(sorted(e)) for e in zip(path,path[1:]))
    J=nx.Graph(sorted(edges))
    assert set(S)<=set(J)
    if all(sum(d==2 for v,d in G.subgraph(A).degree())>=3
           for A in nx.biconnected_components(G) if len(A)>=3):
        assert P(J,S)<=P(G,S)
        C["cost tests with block premise"]+=1
    elif P(J,S)>P(G,S):
        C["pruning failures without block premise"]+=1
    C['pruned vertices']+=len(G)-len(J)
    C['marked cases']+=1
    h=R.randint(2,len(S))
    for labels,p in [([0]*len(S),1),(list(range(h))+[R.randrange(h) for _ in S[h:]],5)]:
        Y=dict(zip(S,labels))
        A=copies(J,Y,p)
        b=sum(d==2 for x,d in A.degree())
        assert min(d for x,d in A.degree())>=2
        assert b==p*P(J,S)+int(len(S)==2 and p==1)
        if p>1:
            assert sum(max(0,d-4) for x,d in A.degree())>=p*len(S)-4*h
        C['articulation tests']+=1

def blocksum(G):
    parts=[G.subgraph(A) for A in nx.biconnected_components(G) if len(A)>=3]
    if not parts:return
    q=len(parts)
    d=sum(k<3 for x,k in G.degree())
    b=sum(k==2 for H in parts for x,k in H.degree())
    assert b<=d+2*q-2
    C['block sums']+=1

arithmetic()
for G in nx.graph_atlas_g():
    if len(G)<2 or not nx.is_connected(G):continue
    blocksum(G)
    for _ in range(2):test(G)
for name,count in sorted(C.items()):print(name,count)
