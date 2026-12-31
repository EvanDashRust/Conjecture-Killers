"""Finite controls for the common-apex comparisons. Requires NetworkX.
These tests do not verify the structural, limiting or comparison theorems.
"""
from fractions import Fraction
from itertools import product,combinations
import networkx as nx

def shells():
    count=0
    for K in [2**i for i in range(7,13)]:
        for x in range(K,2*K-1):
            for p in (1<<i for i in range(K.bit_length())):
                D=1<<((x+p).bit_length()-1)
                assert D in (K,2*K) and p<=D//2
                D0=2*K if p<K else 4*K
                assert D0>=p*4 and 0<=x-p<D0
                bill=Fraction(1,D)+Fraction(2,D0)
                assert bill>=Fraction(1,K)
                if p<K:assert bill>=Fraction(3,2*K)
                if p<=40 and x+40<2*K:assert bill>=Fraction(2,K)
                count+=1
    top=0
    for D in (256,512,1024):
        for x in range(2*D):
            for p in (1<<j for j in range(D.bit_length())):
                if p<=D//2 and 3*D//2<=x+p<2*D:
                    assert D<=x<2*D
                    top+=1
                if p<=D//4 and 3*D//2<=x-p+D<2*D:
                    assert D//2<=x<5*D//4
                    top+=1
    print('Shell payments',count,'top-half tests',top)

def quotas():
    n=0
    for k,a in product(range(51),repeat=2):
        if a+k<2 or k==0 and a<3:continue
        for b in range(max(0,a-k-1), a+1):
            # Weighted root contribution times two. In the alternating
            # case, use a small mark or the two large placements.
            bonus=2 if k+b<a else 1
            assert k+b+bonus>=a+1 and 3*k+2*b+2>=a+3
            n+=1
    count=0
    for d in range(3,81):
        for P in (d,100,1600):
            for i,j in product(range(15),repeat=2):
                q,b=1<<i,1<<j
                if q<=2*P or q==b:continue
                assert abs(q-b)>d
                count+=1
    print('Serial quotas',n,'large-placement separations',count)

def parity():
    graphs=checks=0
    for B in nx.graph_atlas_g():
        if len(B)<3 or len(B)>6 or not nx.is_biconnected(B):continue
        graphs+=1
        for x,y,z in combinations(B,3):
            par=lambda a,b:{(len(p)-1)%2 for p in nx.all_simple_paths(B,a,b)}
            xy,yz,xz=par(x,y),par(y,z),par(x,z)
            for u in xy:
                assert any((u+v)%2 in xz for v in yz)
                checks+=1
    print('Three-site parity tests',checks,'blocks',graphs)

def doubling():
    tests=0
    for A in nx.graph_atlas_g():
        if not 3<=len(A)<=6 or not nx.is_connected(A):continue
        for v in A:
            if A.degree(v)!=2 or min(A.degree(u) for u in A if u!=v)<3:continue
            A2=nx.relabel_nodes(A,{u:u+len(A) for u in A if u!=v})
            B=nx.compose(A,A2)
            assert min(dict(B.degree()).values())>=3
            assert set(A)&set(A2)=={v}
            for U in nx.biconnected_components(B):assert U<=set(A) or U<=set(A2)
            tests+=1
    assert tests>0
    print('Single-site duplications',tests)

def donor():
    n=0
    for P,j,t in product((16,25,100,1600),range(3),range(3,80)):
        for l in (1,2,P//2,P):
            discount=t+1+t*l-j
            assert t<=discount<=(P+2)*t
            n+=1
    print('Fresh donor arithmetic',n)

def forced():
    n=0
    for r in range(2,101):
        for k in range(r+1):
            p=Fraction(k,r)
            assert k-p>=p
            n+=1
    print('Forward-entropy extra-arm credits',n)

if __name__=='__main__':
    shells()
    quotas()
    parity()
    doubling()
    donor()
    forced()
