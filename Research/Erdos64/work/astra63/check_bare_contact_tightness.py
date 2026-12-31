"""Finite rank arithmetic and actual route layouts for bare_contact_tightness.md.
No asymptotic comparison theorem is verified by this script.
"""
from itertools import permutations, combinations
from collections import Counter

counts = Counter()


def permutations_checked():
    for n in range(2,9):
        for p in permutations(range(n)):
            inv = [(i,j) for i,j in combinations(range(n),2) if p[i]>p[j]]
            sx = sum(j-i for i,j in inv)
            sy = sum(p[i]-p[j] for i,j in inv)
            assert 2*sx == 2*sy == sum((i-a)**2 for i,a in enumerate(p))
            for i,j in inv:
                hits = sum((k<i or k>j) and p[j]<a<p[i] for k,a in enumerate(p))
                assert hits >= p[i]-p[j]-(j-i)
            counts["permutations"] += 1


def edge(u,v):
    return frozenset((u,v))


def used(w):
    return {edge(u,v) for u,v in zip(w,w[1:])}


def verify(path, old, extra, keep=(), skip=()):
    assert len(path)==len(set(path))
    assert path[0]==old[0] and path[-1]==old[-1]
    assert used(path) <= used(old)|set(extra)
    assert set(keep) <= used(path)
    assert set(skip).isdisjoint(path)


def reversal(old, e1,e2):
    a,b=sorted(map(old.index,e1))
    c,d=sorted(map(old.index,e2))
    if c<a:
        a,b,c,d=c,d,a,b
    assert a<c<b<d
    return old[:a+1]+old[c:b+1][::-1]+old[d:]


def jump(old,e):
    a,b=sorted(map(old.index,e))
    return old[:a+1]+old[b:]


def X(i): return ('x',i)
def Y(i): return ('y',i)
def Z(i): return ('z',i)


N = 13
xs,ys,zs=[[fun(i) for i in range(N)] for fun in [X,Y,Z]]


def check_straddling():
    for rev in [False, True]:
        old=xs+(ys if rev else ys[::-1])
        g=edge(old[N-1],old[N])
        for i,j in permutations(range(1,N-1),2):
            if abs(i-j)<4: continue
            a=edge(X(i),Y(j))
            for r in range(N):
                b=edge(X(r),Y(r))
                if min(abs(r-i),abs(r-j))<2: continue
                if rev != ((r-i)*(r-j)>0): continue
                path=reversal(old,a,b)
                verify(path,old,[a,b],keep=[g,a,b])
                cx=(min(i,r),max(i,r))
                cy=(min(j,r),max(j,r))
                for t in range(N):
                    assert (X(t) not in path)==(cx[0]<t<cx[1])
                    assert (Y(t) not in path)==(cy[0]<t<cy[1])
                if not rev:
                    assert any(X(t) in path and Y(t) not in path for t in range(N))
                else:
                    assert all((X(t) in path)!=(Y(t) in path)
                               for t in range(min(i,j)+1,max(i,j)))
                counts["straddling exchanges"]+=1


def oneside():
    for reverse in [False, True]:
        old=(ys+xs[::-1] if reverse else xs+ys[::-1])+zs
        g=edge(old[-N-1],old[-N])
        for side in (X,Y):
            other=Y if side==X else X
            for i,j in permutations(range(3,10),2):
                h=edge(side(i),other(j))
                p=jump(old,h)
                verify(p,old,[h],keep=[h,g])
                u,v=sorted(map(p.index,h))
                assert (p.index(X(1))<=u and p.index(Y(1))>=v) or (p.index(Y(1))<=u and p.index(X(1))>=v)
                counts["new reserves in one flank"]+=1
                h=edge(side(i),Z(j))
                p=jump(old,h)
                verify(p,old,[h],keep=[h])
                assert (X(1) in p) != reverse
                assert (Y(1) in p) == reverse
                counts["new reserves to the tail"]+=1
                if abs(i-j)<4: continue
                a,b=sorted([side(i),side(j)],key=old.index)
                h2=edge(a,Z(1))
                h3=edge(b,Z(10))
                p=reversal(old,h2,h3)
                verify(p,old,[h2,h3],keep=[g,h2,h3])
                assert all(side(t) not in p and other(t) in p for t in range(min(i,j)+1,max(i,j)))
                counts["tail reversals"]+=1
        for side in (X,Y):
            for flip in [False,True]:
                p=jump(old,edge(X(1),Y(1)))
                L=side(8 if flip else 4)
                R=side(4 if flip else 8)
                p=p[:p.index(Z(2))+1]+[side(i) for i in (range(8,3,-1) if flip else range(4,9))]+p[p.index(Z(10)):]
                edges=[edge(X(1),Y(1)),edge(Z(2),L),edge(Z(10),R)]
                verify(p,old,edges,keep=edges+[g])
                counts["tail detours"]+=1

if __name__=='__main__':
    permutations_checked()
    check_straddling()
    oneside()
    for name,n in counts.items():
        print(name,n)
    print("all finite routings and rank checks passed")
