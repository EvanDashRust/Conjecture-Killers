"""Finite controls for matching supports and common-rank tree laws."""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def crossing(edges,A):
    return sum((a in A)^(b in A) for a,b in edges)


def prune(V,edges,c):
    killed=[]
    while V:
        victim=None
        for j in range(1,len(V)//2+1):
            for B in combinations(sorted(V),j):
                if crossing(edges,B)<c*j:
                    victim=set(B)
                    break
            if victim:
                break
        if not victim:
            break
        killed.append(victim)
        V=V-victim
        edges=[(u,v) for u,v in edges if u in V and v in V]
    return V,edges,killed


def pruning():
    rng=Random(745246)
    runs=0
    profiles=0
    for _ in range(20):
        # Small exact costs in place of the loose asymptotic constants.
        n=10
        labels=set(range(n))
        all_edges=[]
        for j in range(4):
            p=list(range(n))
            rng.shuffle(p)
            all_edges+=list(zip(p[::2],p[1::2]))
        start,edges,_=prune(labels,all_edges,F(1,2))
        if len(start)<6:
            continue
        V=start.copy()
        C=0
        for j in range(1,7):
            if not edges:
                break
            edges.pop(rng.randrange(len(edges)))
            C+=1
            V,edges,lost=prune(V,edges,F(1,32))
            if C<F(1,2)*len(start)/8:
                assert len(start-V)<=4*C and len(V)>len(start)/2
            runs+=1
            for a in range(1,len(V)//2+1):
                for S in combinations(sorted(V),a):
                    b=crossing(edges,S)
                    assert b>=F(a,32)
                    profiles+=1
    # An actual low-charge iteration losing a site.
    for n in range(9,13):
        A=set(range(n))
        E=list(combinations(range(n-1),2))+[(0,n-1)]
        assert prune(A,E,F(1))[0]==A
        V,new,lost=prune(A,E[:-1],F(1,16))
        assert lost==[{n-1}] and len(V)>n/2 and len(A-V)<=2
    return runs,profiles


def erase(walk,T):
    short=[]
    for v in walk:
        if v in short:
            short=short[:short.index(v)+1]
        else:
            short.append(v)
    return short[max(i for i,v in enumerate(short) if v in T):]


def walk_law():
    # One-factorization of K6. Different matching lifts share actual sites.
    n=6
    degree=5
    rng=Random(86738)
    paths={}
    for x in range(5):
        pairs=[(5,x)]+[((x-t)%5,(x+t)%5) for t in (1,2)]
        middle=list(range(6,18))
        rng.shuffle(middle)
        for a,b in pairs:
            path=[a]+middle[:3]+[b]
            del middle[:3]
            paths[a,b]=path
            paths[b,a]=path[::-1]
    lifts=[set(paths[a,b]) for a,b in combinations(range(n),2)]
    assert max(sum(u in path for path in lifts) for u in range(18))<=degree
    # Exact three steps of the symmetric, half-lazy walk.
    count=0
    tests=0
    for tree in ({0,1},{0,2,4},{1,2,4,5}):
        law=[([u],F(1,len(tree))) for u in sorted(tree)]
        for _ in range(3):
            new=[]
            for w,prob in law:
                a=w[-1]
                for b in range(n):
                    if a==b:
                        new.append((w,prob/2))
                    else:
                        new.append((w+paths[a,b][1:],prob/(2*degree)))
            law=new
        stripped=[(erase(w,tree),p) for w,p in law]
        count+=len(law)
        assert sum(p for w,p in law)==1
        for u in range(n):
            assert sum(p for w,p in stripped if w[-1]==u)<=F(1,len(tree))
        assert all(len(w)==len(set(w)) and w[0] in tree and set(w[1:]).isdisjoint(tree)
                   for w,p in stripped)
        wt=[sum(p for w,p in stripped if not path.isdisjoint(w)) for path in lifts]
        assert sum(wt)<=degree*sum(p*len(w) for w,p in stripped)
        for theta in (F(1,8),F(1,4),F(3,8),F(1,2),F(3,4),F(7,8),F(1)):
            permitted=[path for path,c in zip(lifts,wt) if c<=theta]
            assert theta*(len(lifts)-len(permitted))<=sum(wt)
            touched=set().union(*permitted)
            assert sum(p for w,p in stripped if not touched.isdisjoint(w))<=theta*len(permitted)
            tests+=1
    return count,tests


def powers():
    count=0
    for den in (4,16,199,600):
        for a in range(1,(den-1)//3+1):
            w=F(a,den)
            u=(1-3*w)/10
            e=w+u
            b0=2*e+u
            b1=b0+u
            gamma=b1+u
            assert 0<w<e and w+gamma<1 and e+w<b0<b1<gamma
            assert 2*e<b0 and 1+w-e<1 and e<gamma
            count+=1
    return count


if __name__=="__main__":
    print("pruning histories and checked cuts",*pruning())
    print("lifted walks and hit-budget tests",*walk_law())
    print("strict exponent schedules",powers())
