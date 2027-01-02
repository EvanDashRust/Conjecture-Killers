"""Finite tests for multiple ordered crossings and selection with resets.

Synthetic rails verify ordering, intersection guards and the discrete
reassembly; they are not assumed to satisfy the analytic hypotheses.
"""
from collections import Counter
from random import Random
import networkx as nx


def realizable(rows, C):
    # Each row gives one candidate per input list. Record which are usable
    # as last switches while keeping both coordinates strictly increasing.
    if not rows:
        return []
    K = len(rows[0])
    latest = {i:[i] for i in range(K)}
    cap = max(max(Counter(x[y] for x in row).values())
              for row in rows for y in (0,1))
    for pos in range(1,len(rows)):
        a,b = rows[pos-1],rows[pos]
        assert all(all(x<=y for x,y in zip(p,q)) for p,q in zip(a,b))
        assert any(max(p[j] for p in a)<min(q[j] for q in b) for j in (0,1))
        new = {}
        for i,q in enumerate(b):
            for j,path in latest.items():
                if all(x<y for x,y in zip(a[j],q)):
                    new[i] = path+[i]
                    break
        assert len(new) >= len(latest)-cap
        latest = new
        C["extensions"] += 1
    return next(iter(latest.values()),None)


def strips():
    C = Counter()
    rng = Random(1811)
    for K in (2,3,5,8):
        for _ in range(30):
            n = rng.randint(12, 30)
            rows = []
            X = Y = 20
            lengths = [rng.randrange(100,180) for _ in range(n)]
            for i,h in enumerate(lengths):
                if i%2:
                    Y += h
                else:
                    X += h
                if i == n-1:
                    continue
                row = [(X+j,Y+j) for j in range(K)]
                if i:
                    # The short coordinate repeats at exactly one site of
                    # the same list. Reverse the order of the list names.
                    if i%2:
                        X += K-1
                    else:
                        Y += K-1
                    row = [(X+j,Y+j) for j in range(K)]
                    if i%2:
                        row.reverse()
                    low = i%2 ^ 1
                    assert any(x[low] == y[low] for x,y in zip(rows[-1],row))
                    assert all(x1 <= y1 and x2 <= y2 for x1,x2 in rows[-1]
                               for y1,y2 in row)
                    C["internal repeats"] += 1
                rows.append(row)
            assert realizable(rows,C) is not None
            selected = [rows[-1][rng.randrange(K)]]
            for earlier in reversed(rows[:-1]):
                a,b = selected[-1]
                selected.append(next((x,y) for x,y in earlier if x<a and y<b))
            route = selected[::-1]
            x,y = X+K+10,Y+K+10
            rail = 0
            p = [(0,0)]
            for i,xy in enumerate(route):
                p.extend((rail,h) for h in range(p[-1][1]+1,xy[rail]+1))
                p.append(("switch",i))
                rail ^= 1
                p.append((rail,xy[rail]))
            p.extend((rail,h) for h in range(p[-1][1]+1,(x,y)[rail]+1))
            assert len(set(p)) == len(p)
            assert rail == (n-1)%2
            assert len(p)-1 >= sum(lengths[i]-2*K for i in range(n))
            C["paths"] += 1
    print("Strict selection", C["extensions"], "steps",
          C["internal repeats"], "within-list ties", C["paths"], "simple paths")


def protected():
    rng, C = Random(87534), Counter()
    for n in range(15,41):
        for flip in (False,True):
            P = list(range(4*n))
            X = nx.path_graph(P)
            A, B = P[n//2:n+n//2],P[2*n:3*n][::-1]
            left = A[-1]+3
            right = (B[0]+5 if flip else A[0]-4)
            E = [left,("e",0),right]
            ends = [[A[1],("u",0),B[1]],[A[-2],("v",0),B[-2]]]
            for path in [E]+ends:
                nx.add_path(X,path)
            changed = []
            for i in range(3,n-4):
                z = ("ordinary",i)
                nx.add_path(X,[A[i],z,B[i]])
                if rng.randrange(2):
                    changed.append((A[i],z))
            old_low = {x for x in X if X.degree(x)<3}
            X.remove_edges_from(changed)
            Y = set(A[1:-1]+B[1:-1]+E+ends[0]+ends[1])
            Z = next(z for z in nx.biconnected_components(X) if Y<=z)
            K = X.subgraph(Z)
            assert len([x for x in K if K.degree(x)<3]) <= len(old_low)+2*len(changed)+4
            exterior = K.subgraph((Z & set(P+E+ends[0]+ends[1])) - set(A[3:-3]+B[3:-3]))
            assert nx.has_path(exterior,A[1],B[-2])
            C["cuts"] += 1
            C["edges"] += len(changed)
    print("Persistence", C["cuts"], "surviving protected blocks",
          C["edges"], "removed edges")


def filters():
    rng,C = Random(5832),Counter()
    for _ in range(80):
        x=y=0
        lists=[[(0,0)] for _ in range(4)]
        bands=[]
        for j in range(25):
            side=rng.randrange(2)
            size=rng.randrange(160,270)
            start=(x,y)[side]
            x += size if side==0 else 5
            y += size if side==1 else 5
            bands.append((side,start+10,start+size-10))
            for i,L in enumerate(lists):
                if rng.randrange(4):
                    L.append((x+i,y+i))
        for L in lists:
            L.append((x+10,y+10))
        kept=set(range(len(bands)))
        for L in lists:
            for u,v in zip(L,L[1:]):
                group=[set(),set()]
                for i,(side,a,b) in enumerate(bands):
                    if i in kept and u[side]<a and v[side]>b:
                        group[side].add(i)
                totals=[sum(bands[j][2]-bands[j][1] for j in S) for S in group]
                assert all(totals[j]<=v[j]-u[j] for j in (0,1))
                kept -= group[int(totals[1]<totals[0])]
                C["gaps"]+=1
        for i,j in zip(sorted(kept), sorted(kept)[1:]):
            h,a,b = bands[i]
            t,c,d = bands[j]
            if h==t:
                continue
            for L in lists:
                assert any(x[h]>b and x[t]<c for x in L[1:-1])
                C["switches"] += 1
    print("Lighter-side filter", C["gaps"], "gaps",
          C["switches"], "available real switches")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Require assertions")
    strips()
    protected()
    filters()
