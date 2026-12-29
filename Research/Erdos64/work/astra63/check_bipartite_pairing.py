"""Local arithmetic checks, no certification of graph-theoretic input."""
from itertools import product, combinations
from collections import Counter


def tree_edges(n, word):
    deg = Counter(word)
    unused = set(range(n))
    edges = []
    for x in word:
        a = min(j for j in unused if deg[j] == 0)
        edges.append((a,x))
        deg[x] -= 1
        unused.remove(a)
    return edges + [tuple(unused)]


def trees():
    passed = Counter()
    ncases = 0
    for n in range(2,6):
        for word in product(range(n),repeat=n-2):
            adj = [set() for _ in range(n)]
            for i,j in tree_edges(n,word):
                adj[i].add(j)
                adj[j].add(i)
            dist = [[n]*n for _ in range(n)]
            for i in range(n):
                dist[i][i]=0
                for j in adj[i]:
                    dist[i][j]=1
            for k,i,j in product(range(n),repeat=3):
                dist[i][j] = min(dist[i][j],dist[i][k]+dist[k][j])
            for z in range(-1,n):
                ncases += 1
                # A contact assignment is a pair of masks, one per site per
                # rail. 0 for no hit, otherwise first or second rail site.
                def visit(A, gap):
                    i=len(A)
                    if i==n:
                        if sum(len(set(a for a in side if a)) for side in zip(*A))<3:
                            return
                        passed[n,z>=0]+=1
                        return
                    for a in product(range(3),repeat=2):
                        d=len(adj[i])+sum(bool(x) for x in a)
                        if (i==z and d!=2) or (i!=z and d<3):
                            continue
                        good=True
                        gaps=gap.copy()
                        for j,b in enumerate(A):
                            if all(a[r]==b[r]!=0 for r in (0,1)):
                                good=False # square
                            for r in (0,1):
                                if not (a[r] and b[r]):
                                    continue
                                cost=dist[i][j]+2
                                if a[r]==b[r]:
                                    if cost%2 or cost in (4,8):
                                        good=False
                                elif cost==4 or gaps[r] not in (0,cost):
                                    good=False
                                else:
                                    gaps[r]=cost
                        if good:
                            visit(A+[a],gaps)
                visit([], [0,0])
    assert set(passed)=={(2,True),(2,False)}
    return ncases,dict(passed)


def rungs():
    # P,Q sites have distinct indices beginning at zero.
    n=0
    for p,q in product(range(2,8),repeat=2):
        for phase in (0,1):
            choices = []
            for i in range(p):
                choices.append([r for k in range(3) for r in combinations(range(q),k)
                                if all((j-i)%2==phase for j in r)
                                and (k<2 or r[1]-r[0]>=4)])
            def visit(A,prev,miss):
                if miss>1:
                    return
                i=len(A)
                if i==p:
                    nonlocal n
                    n+=1
                    used={j for a in A for j in a}
                    if len(used)<q-1:
                        return
                    assert miss==1 and len(used)==q-1
                    x=next(i for i in range(p) if not A[i])
                    y=next(j for j in range(q) if j not in used)
                    assert (y-x)%2==phase # excludes a spare two-step rung
                    return
                for r in choices[i]:
                    if r and r[0]<prev:
                        continue
                    if i and any(abs(a-b)==1 for a in A[-1] for b in r):
                        continue
                    if i>1 and set(A[-2])&set(r):
                        continue
                    visit(A+[r], r[-1] if r else prev,miss+(not r))
            visit([],0,0)
    return n


def crossing():
    n=0
    for b in range(-1000,1001):
        if b<0 and 1-b!=3:
            continue
        if b>0 and 1+b!=3:
            continue
        assert b in (-2,0,2)
        n+=1
    return n


if __name__=="__main__":
    print("Labeled tree checks and surviving shapes",trees())
    print("Direct-rung systems checked through seven sites per rail",rungs())
    print("Flip offsets giving square or octagon",crossing())
