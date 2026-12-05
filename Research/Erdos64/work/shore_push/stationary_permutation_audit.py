"""Direct small physical checks for the seven-site lemma and punctured endpoint accounting."""
from collections import Counter
from itertools import combinations,permutations


def graph(points):
    g={}
    def edge(a,b):
        g.setdefault(a,set()).add(b)
        g.setdefault(b,set()).add(a)
    for r in range(2):
        coords=[p[r] for p in points]
        for i in range(min(coords),max(coords)):
            edge((r,i),(r,i+1))
    for x,y in points:
        edge((0,x),(1,y))
    return g


def short_cycle(points):
    # A qualifying cycle has some rung. Search from its two ends after deleting that rung.
    g=graph(points)
    for x,y in points:
        src,dst=(0,x),(1,y)
        def extend(v,path):
            for w in g[v]:
                if w==dst:
                    if len(path)+1 in (4,8,16):
                        return (*path,dst)
                elif w not in path and len(path)<15:
                    got=extend(w,(*path,w))
                    if got:
                        return got
        found=extend(src,(src,))
        if found:
            assert len(found)==len(set(found))
            assert all(v in g[u] for u,v in zip(found,found[1:]+found[:1]))
            return found
    return ()


def internal_sites(m,holes):
    n=m+holes
    return [(0,*mid,n-1) for mid in combinations(range(1,n-1),m-2)]


def run():
    hist=Counter()
    for gap in range(-100,101):
        pts=[(i,i+(gap if i%2 else 0)) for i in range(7)]
        if len({y for _,y in pts})<7:
            continue
        c=short_cycle(pts)
        assert c,pts
        hist[len(c)]+=1
    print('Seven-site offsets −100..100, counts by verified physical cycle length:',dict(sorted(hist.items())))
    marks=Counter()
    for m in range(2,7):
        for hx in range(3):
            for hy in range(3):
                for x in internal_sites(m,hx):
                    for coords in internal_sites(m,hy):
                        for y in permutations(coords):
                            marks['total']+=1
                            if any(y[i]>y[j] and (x[j]-x[i]+y[i]-y[j])%4!=2
                                   for i,j in combinations(range(m),2)):
                                continue
                            marks['no_good_inversion']+=1
                            pts=list(zip(x,y))
                            if short_cycle(pts):
                                continue
                            marks['no_short_cycle_or_good_inversion']+=1
                            assert m<=21*(hx+hy)+1
                            if hx==0:
                                assert m<=16*hy+1
    print('All placements with 2..6 matching sites and 0..2 holes on each axis:',dict(marks))


if __name__=='__main__':
    run()
