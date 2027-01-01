"""LPs on cubic completions with induced cuts and partial matchings.
The pricing problem with free reuse of designated edges is tested separately.
All primal and dual column inequalities are evaluated over the rationals.
"""
from fractions import Fraction
from collections import Counter
from random import Random
import networkx as nx
import numpy as np
from scipy.optimize import linprog
from check_graphs import circuits, mask_edges, three_connected, bitlist, integral, mask


def graphs(seed,n):
    rng=Random(seed*12345+n)
    g=nx.complete_graph(4)
    # Grow by a mixture of triangle substitutions and two-edge splits.
    for i in range(4,n,2):
        if rng.random() < (seed%8)/7:
            v=rng.randrange(i)
            a,b,c=sorted(g[v])
            g.remove_edge(v,b)
            g.remove_edge(v,c)
            g.add_edges_from([(v,i),(v,i+1),(i,i+1),(i,b),(i+1,c)])
        else:
            a,b=rng.sample(mask_edges(g),2)
            g.remove_edges_from([a,b])
            g.add_edges_from([(a[0],i),(a[1],i),(b[0],i+1),(b[1],i+1),(i,i+1)])
    return g


def matchings(g,es,rng,count):
    seen=set()
    for _ in range(count*2):
        order=rng.sample(es,len(es))
        pts=set()
        picked=[]
        target=rng.randint(4,len(g)//2)
        for u,v in order:
            if u not in pts and v not in pts:
                pts.update([u,v])
                picked.append((u,v))
                if len(picked)==target:
                    break
        if len(picked)==target:
            seen.add(mask(es,picked))
        if len(seen)>=count:
            break
    return sorted(seen)


def exact_fraction(es,cir,f,outside):
    cs = [c for c in cir if (c&f).bit_count()>=3]
    cols = [i for i in range(len(es)) if not outside or not (f>>i)&1]
    rows = np.array(cols,dtype=np.int64)
    mm = (np.array(cs,dtype=np.int64)[:,None] >> rows[None,:]) & 1
    pts = [(c&f).bit_count() for c in cs]
    sol = linprog(-np.array(pts),A_ub=mm.T,b_ub=np.ones(len(cols)),method="highs")
    assert sol.success
    def rat(x):
        return Fraction(float(x)).limit_denominator(1000000)
    pack = {j:rat(x) for j,x in enumerate(sol.x) if x>1e-9}
    dual = {i:rat(-v) for i,v in zip(cols,sol.ineqlin.marginals) if v < -1e-9}
    assert min(pack.values())>0 and min(dual.values())>0
    assert all(sum(v for j,v in pack.items() if cs[j]>>i&1)<=1 for i in cols)
    den = 1
    for x in dual.values():
        den *= x.denominator
    nums = [(i,int(v*den)) for i,v in dual.items()]
    assert all(sum(v for i,v in nums if c>>i&1) >= score*den for c,score in zip(cs,pts))
    answer = sum(v*pts[j] for j,v in pack.items())
    assert answer==sum(dual.values())
    return answer,dict(edges=es,F=f,dual={i:str(v) for i,v in dual.items()},
                       pack={cs[j]:str(v) for j,v in pack.items()},opt=str(answer))


def run():
    rng=Random(139978)
    lows = {}
    bysize = Counter()
    first = {}
    for n in (10,12,14,16,18):
        for seed in range(60):
            g = graphs(seed,n)
            assert len(g)==n and three_connected(g)
            es = mask_edges(g)
            cir = circuits(g,es)
            for f in matchings(g,es,rng,8):
                s = f.bit_count()
                bysize[s]+=1
                x = integral(cir,f)
                y,receipt = exact_fraction(es,cir,f,False)
                z,support = exact_fraction(es,cir,f,True)
                assert x<=y<=s and y<=z<=2*s
                for key,val,data in [('integral',Fraction(x,s),receipt),
                                     ('all',y/s,receipt),('outside',z/s,support)]:
                    if val < lows.get((s,key),100):
                        lows[s,key]=val
                    if val < lows.get(key,100):
                        lows[key]=val
                        first[key]=(n,seed,es,f,data)
    print("Tests per matching size and minimum ratios (integral, LP, outside LP)")
    for s in sorted(bysize):
        print(s,bysize[s],*(str(lows[s,key]) for key in ['integral','all','outside']))
    for key in ['integral','all','outside']:
        n,seed,es,f,data=first[key]
        print("Witness",key, "ratio", lows[key], "order",n,"seed",seed,
              "designated",list(bitlist(f)),"LP value",data['opt'])


if __name__=="__main__":
    assert __debug__
    run()
