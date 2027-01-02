"""Finite controls for expander_bag_pairs and expander_balanced_paths.

Run with python -B expander_bag_checks.py. Floating point tests exercise
the trace calculations, with explicit slack. The rank checks are exact.
"""
import os
from itertools import combinations
from math import exp
from random import Random

os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"

import networkx as nx
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp


def rank_tests():
    rng=Random(47763)
    graphs=tests=0
    for _ in range(28):
        h=3
        n=10
        X=nx.Graph()
        X.add_nodes_from(range(n))
        core=range(8)
        for i,j in combinations(core,2):
            if rng.randrange(5):
                X.add_edge(i,j)
        for v in (8,9):
            X.add_edge(v,rng.randrange(8))
        if nx.node_connectivity(X.subgraph(core))<3:
            continue
        graphs+=1
        giants=[]
        for j in range(h):
            for damage in combinations(X,j):
                K=X.subgraph(set(X)-set(damage))
                G=max(nx.connected_components(K),key=len)
                assert len(set(core) & G)>=8-j
                giants.append((j,sum(1<<i for i in G)))
        rank=[]
        for U in range(1<<n):
            rank.append(next((j for j,G in giants if not U&G),h))
        for U in range(1<<n):
            for i,j in combinations(range(n),2):
                a,b=1<<i,1<<j
                if U&(a|b):
                    continue
                assert rank[U|a|b]+rank[U]<=rank[U|a]+rank[U|b]
                tests+=1
        # Every giant meets these sites, even with two simultaneous losses.
        U=0
        for i in (9,8,0,1,2):
            if rank[U|1<<i]>rank[U]:
                U|=1<<i
        assert rank[U]==h==U.bit_count()
        for j,G in giants:
            assert (U&G).bit_count()>=h-j
    print("graphs and elementary rank inequalities",graphs,tests)


def minimize_trace(S):
    h=len(S)
    I=np.eye(h)
    B=np.linalg.qr((I-1/h)[:,:-1])[0]

    def dual(x,full=False):
        A=B.T@(-S-np.diag(x))@B
        w,Q=np.linalg.eigh(A)
        z=logsumexp(w)
        U=B@Q
        X=(U*np.exp(w-z))@U.T
        cost=z+4*x.mean()
        if full:
            return X,-cost
        return cost,4/h-np.diag(X)

    run=minimize(dual,np.zeros(h),jac=True,method="L-BFGS-B",
                 bounds=[(0,None)]*h,options={"ftol":1.e-13,"gtol":1.e-10})
    X,f=dual(run.x,True)
    assert np.diag(X).max()<4/h+1.e-5
    assert abs(run.x@(4/h-np.diag(X)))<1.e-5
    assert abs(X.sum())<1.e-9 and abs(np.trace(X)-1)<1.e-9
    return X,f


def matching(h,pairs):
    L=np.zeros((h,h))
    for i,j in pairs:
        L[i,i]+=1
        L[j,j]+=1
        L[i,j]-=1
        L[j,i]-=1
    return L


def entropy_tests():
    rng=Random(35348)
    steps=cuts=0
    for h in (8,10,12):
        # Leave the last site unused, forcing the active cap in the limit.
        S=np.zeros((h,h))
        X,f=minimize_trace(S)
        for i in range(55):
            sites=list(range(h-1))
            rng.shuffle(sites)
            L=matching(h,list(zip(sites[0::2],sites[1::2])))
            S+=L
            X1,f1=minimize_trace(S)
            assert f1-f+1.e-5>=(1-exp(-2))/2*np.trace(X@L)
            X,f=X1,f1
            steps+=1
        assert abs(X[-1,-1]-4/h)<1.e-5 and f>=1
        for b in range((h+3)//4,3*h//4+1):
            for group in combinations(range(h),b):
                x=np.zeros(h)
                x[list(group)]=1
                assert x@S@x>=3*h/16
                v=(x-x.mean())/np.linalg.norm(x-x.mean())
                assert (v*v).max()<4/h and v@S@v>=f-1.e-5
                cuts+=1
        w,Q=np.linalg.eigh(X)
        U=Q*np.sqrt(np.maximum(w,0))
        for j in range(1<<h):
            a=U@np.array([1 if (j>>i)&1 else -1 for i in range(h)])
            mid=np.median(a)
            if a@a<.5:
                continue
            left=abs(a-mid)>=1/(2*np.sqrt(h))
            if not np.any(left):
                continue
            i=next(i for i in range(h) if left[i])
            assert all(np.linalg.norm(U[i]-U[r])**2>=1/(64*h*(h.bit_length()+1))
                       for r in range(h) if (a[i]-mid)*(a[r]-mid)<=0)
            break
        else:
            raise AssertionError("no sign certificate")
    print("trace steps and endpoint cuts",steps,cuts)


if __name__=="__main__":
    rank_tests()
    entropy_tests()
