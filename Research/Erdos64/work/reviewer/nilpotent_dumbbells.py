"""Literal dumbbells between two sheets over an active pole, in an odd cyclic quotient."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
from class2_winding_audit import A7,H15,paths,sumsets,hit


def spectra(E,edge,s):
    F=tuple(e for e in E if e!=edge);u,v=edge
    R=set()
    for p in paths(F,u,v):
        c=len(p)
        for a in p:
            A=tuple(e for e in E if all(x==a or x not in p for x in e))
            R.update(c+2*(len(z)-1) for z in paths(A,s,a))
    T=sumsets({len(p)-1 for p in paths(F,s,u)}, {len(p)-1 for p in paths(F,v,s)})
    L={len(p) for p in paths(F,u,v)}
    return tuple(map(lambda row:tuple(sorted(row)),(R,T,L)))


def grow(S,A,n):
    for _ in range(n):S=sumsets(S,A)
    return S


def contains_power(S):
    return any(not n&(n-1) for n in S if n>=4)


def middle(r,s):
    return range(1+4*r+2*s,2+7*r+7*s)


def direct(A,B,C):
    return contains_power(sumsets(sumsets(A[0],B[0]),{2*c for c in C}))


def conjugates(A,B,C,k):
    RR=sumsets(A[0],A[0])
    # A connector traverses the entire port-to-port separation twice, in
    # two sheets, then the overall joining path is charged twice.
    Bpath=grow({1+t for t in B[1]},B[2],k-1)
    connector=sumsets(sumsets(C,C),Bpath)
    return contains_power(sumsets(RR,{2*v for v in connector}))


def main():
    types={}
    for E,edges in ((A7,A7),(H15,((5,6),))):
        for edge,s in product(edges,range(3)):
            types.setdefault(spectra(E,edge,s),[]).append((len(E),edge,s))
    hist=Counter();bad=[];triple=0
    for A,B in combinations_with_replacement(types,2):
        for r in range(4):
            for s in range(r+1):
                C=middle(r,s)
                if direct(A,B,C):
                    hist['direct']+=1;continue
                a=[k for k in (1,2) if conjugates(A,B,C,k)]
                b=[k for k in (1,2) if conjugates(B,A,C,k)]
                hist[(tuple(a),tuple(b))]+=1
                if not (a or b):bad.append((types[A][0],types[B][0],r,s,a,b))
                if not a or not b:
                    X,Y=(A,B) if not b else (B,A)
                    assert conjugates(Y,X,C,4)
                    G=sumsets(sumsets(grow(X[0],X[2],2),Y[0]),{2*c for c in C})
                    assert 64 in G and 16 in grow({0},X[2],3)
                    triple+=1
    print('types',len(types),'cases',sum(hist.values()),hist)
    print('single-direction failures',len(bad),'three-lap independent backups',triple)
    assert len(types)==10 and sum(hist.values())==550 and hist['direct']==493 and not bad and triple==5
    triangles()


def triangles():
    successful=[]
    for edge,ports in product(A7,combinations(range(3),2)):
        E=A7+(ports,)
        for s,t in combinations(range(7),2):
            for arms in combinations(paths(E,s,t),3):
                if any(set(x[1:-1])&set(y[1:-1]) for x,y in combinations(arms,2)):continue
                edges=[{tuple(sorted((u,v))) for u,v in zip(p,p[1:])} for p in arms]
                outer=[i for i,row in enumerate(edges) if ports in row]
                if len(outer)!=1:continue
                z,=outer
                a,b=[i for i in range(3) if i!=z]
                if sum(edge in edges[i] for i in (a,b))!=1:continue
                sa,sb,sz=(len(arms[i])-1 for i in (a,b,z))
                if all(hit(sz+8+c,sz+14+c) for c in (sa,sb,sa+sb)):
                    successful.append((edge,ports));break
            else:continue
            break
    print('triangle types with three dyadic windows',len(successful))
    assert len(successful)==27


if __name__=='__main__':main()
