"""Quantifier, segmentation and independent closure checks for path_marks,
path_proper, path_receiver and path_signed_scale. Constants in this file
are synthetic. The previous mathematical estimates are not evaluated.
"""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from random import Random
import networkx as nx

rng=Random(640974)
stats=Counter()


def marked_runs():
    # A model of the consecutive bags, each transition spanning <=3c.
    # For every site the splits where it occurs range over at most 2c.
    # Generate a minimality-compatible designation in each clean run.
    for _ in range(2400):
        c=rng.randint(3,18)
        n=rng.randrange(10,700)
        w=[rng.randrange(3*c+1) for i in range(n)]
        J=set()
        def zone(a,b):
            h=rng.randrange(a,b+1)
            k=h
            while k+1<=b and sum(w[h+1:k+1])<=2*c:k+=1
            assert sum(w[h:k+1])<=8*c
            return set(range(h,k+1))
        for j in range(rng.randint(0,4)):
            J|=zone(0,n-1)
        gone=J|{0,n-1}
        def runs(bad):
            st=0
            for i in sorted(bad|{n}):
                if st<i:yield (st,i-1)
                st=i+1
        first=list(runs(gone))
        assert len(first)<=5
        for a,b in first:
            if sum(w[a:b+1])<=2*c:
                gone.update(range(a,b+1))
            elif rng.getrandbits(1):
                gone.update(zone(a,b))
        second=list(runs(gone))
        assert len(second)<=10
        full=[]
        for a,b in second:
            if sum(w[a:b+1])<=30*c:continue
            i,j=a,b
            while sum(w[a:i])<3*c:i+=1
            while sum(w[j+1:b+1])<3*c:j-=1
            if sum(w[i:j+1])>30*c:
                full.append((i,j))
        assert len(full)<=10
        assert all(sum(w[j+1:k])>2*c for (_,j),(k,_) in zip(full,full[1:]))
        assert sum(w)-sum(sum(w[a:b+1]) for a,b in full)<=1000*c
        # Preserved labels in any fixed gaps can only split between sections.
        breaks=[rng.randrange(4) for _ in range(len(full)+1)]
        parts=Counter()
        for i,(a,b) in enumerate(full):
            parts[sum(breaks[:i+1])]+=sum(w[a:b+1])-16*c
        assert len(parts)<=10 and sum(parts.values())>=sum(w)-1160*c
        stats["bag selections"]+=1
        stats["retained long strips"]+=len(full)


def literal_arms():
    # Distinct original labels. The unused joints of arms can occur on
    # the connecting path. No two chosen arms need identical spectra.
    for k in range(3,8):
        G=nx.path_graph(k)
        x=k
        arms=[]
        for i in range(k):
            m=2*i+k+1
            left=[i,m,x]
            right=[i,m,m+1,x]
            nx.add_path(G,left)
            nx.add_path(G,right)
            arms.append([left,right])
        for i,j in combinations(range(k),2):
            attained=set()
            for l,r in product(arms[i],arms[j]):
                C=l[::-1]+list(range(i+1,j))+r
                assert C[0]==C[-1]==x
                assert nx.is_simple_path(G,C[:-1]) and G.has_edge(C[-2],x)
                attained.add(len(C)-1)
                stats["actual cyclic arm choices"]+=1
                stats["choices over another marked joint"]+=j>i+1
            assert attained==set(range(4+j-i,7+j-i))
        for i in range(1,k+1):
            Q=k+1+i
            d=2+i
            a=7+Q
            b=2*a+Q
            u=3+Q
            v=2*u+Q
            for gap in range(1,2*Q+1):
                bottom,top=a+u+gap,b+v+gap
                assert top-2*bottom==2*Q-gap>=0
                assert (1<<(bottom-1).bit_length())<=top
                stats["dyadic closures"]+=1


def smallest():
    # Brute-force the choice with four inner boundary sites for site graphs.
    for _ in range(120):
        n=10
        G=nx.path_graph(n)
        for i in range(n):
            for j in range(i+2,n):
                if rng.randrange(12)==0:G.add_edge(i,j)
        M=set(rng.sample(range(n),rng.randrange(2,6)))
        use=[]
        for k in range(2,n+1):
            for v in combinations(range(n),k):
                V=set(v)
                if len(V&M)<2:continue
                J={i for i in v if set(G[i])-V}
                if len(J)<=4 and nx.is_connected(G.subgraph(v)):
                    use.append((V,J))
            if use:break
        assert use
        for V,J in use:
            for l in range(1,len(V)):
                for u in combinations(sorted(V-J),l):
                    if not nx.is_connected(G.subgraph(u)):continue
                    B={i for i in u if set(G[i])&(V-set(u))}
                    if len(B)<=4:
                        assert len(M&set(u))<=1
                        stats["minimal subproblems"]+=1


def prices():
    for target in range(6,250):
        D=3*target
        for B in range(0,target+1):
            d=F(D-B,2)
            assert d>=target and B<=d
            for delta in (F(1,5),F(1,1000)):
                assert (2+delta)*d-(d+B)>=delta*D/3
                stats["one-third endpoint checks"]+=1
    for _ in range(6000):
        D=rng.randint(100,50000)
        d=rng.randint((D+2)//3,12*D)
        R=rng.randint(1,100)
        hi=d+2*(R+1)*D
        assert hi<=(7+6*R)*d
        P=(18+12*R)*d+1
        assert P-2*d-hi>P//2
        c=F(1,rng.randint(2,300))
        eps=c/12
        assert c*d-eps*D>=(c-3*eps)*d>0
        stats["partner and order bounds"]+=1
    for rho in (F(1,4),F(1,8),F(1,1200)):
        for K in range(1,47):
            H=int(10*(K+1)/rho)+1
            for T in (1,3,14,185):
                assert rho*T*H-3*K*T>=rho*T*H/2
                stats["bridge and group charges"]+=1


if __name__=="__main__":
    marked_runs()
    literal_arms()
    smallest()
    prices()
    for key in sorted(stats):
        print(key,stats[key])
