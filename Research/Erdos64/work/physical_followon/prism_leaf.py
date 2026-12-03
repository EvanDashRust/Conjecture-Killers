"""Complete one five-column prism leaf and test the global optimum exactly."""
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy/review'))
from verify_completion import optimal_colorings

def match(z):
    if not z:
        yield []
        return
    a,*rest=z
    for b in rest:
        for tail in match([u for u in rest if u!=b]):yield [(a,b)]+tail


def circuits(n,E,sizes):
    adj=[[] for _ in range(n)]
    for i,(x,y) in enumerate(E):adj[x].append((y,i));adj[y].append((x,i))
    bound=max(sizes)
    for root in range(n):
        def walk(P,vs,edges):
            for w,i in adj[P[-1]]:
                if w==root and len(P) in sizes and P[1]<P[-1]:yield P,edges+[i]
                elif w>root and w not in vs and len(P)<bound:
                    yield from walk(P+[w],vs|{w},edges+[i])
        yield from walk([root],{root},[])


def base():
    T=[(i,i+5) for i in range(5)]
    for j in (0,5):
        for i in range(5):T.extend([(j+i,j+10+i),(j+10+i,j+(i+1)%5)])
    return T


def main():
    T=base()+[(10,20)]
    E0=set(tuple(sorted(e)) for e in T)
    assert not list(circuits(21,T,{4,8,16}))
    h=Counter();sol=[];reject=[]
    for A,B in product(match(list(range(11,15))),match(list(range(15,21)))):
        M=A+B;E=T+M
        h['enumerated']+=1
        if list(circuits(21,E,{3,4})):continue
        h['girth>=5']+=1
        opt,_,opts=optimal_colorings(21,E)
        if opt!=len(M):
            mask=next(iter(opts))
            y=next(a for a,b in M if b==20)
            inside=[edge for edge in E if 20 not in edge]
            interior_opt,_,interior_colors=optimal_colorings(20,inside)
            parities={(c>>10^c>>y)&1 for c in interior_colors}
            assert interior_opt==4 and parities=={0,1}
            bad=sum(((mask>>a^mask>>b)&1)==0 for a,b in E)
            assert bad==opt
            reject.append(dict(M=M,strictly_better_color=mask,defects=opt,free=y,interior_parity=sorted(parities)))
            continue
        h['optimal']+=1
        found={}
        for P,I in circuits(21,E,{8,16}):
            hits=sum(i>=len(T) for i in I)
            if hits<=2:found.setdefault(len(P),P)
        h['eligible '+str(min(found,default=0))]+=1
        sol.append(dict(M=M,cycles=found))
    print(h)
    A=[set() for _ in range(20)]
    for a,b in base():A[a].add(b);A[b].add(a)
    costs={}
    for dest in range(11,20):
        def paths(v,seen):
            if v==dest:
                yield len(seen)
                return
            for w in A[v]-seen:yield from paths(w,seen|{w})
        costs[dest]=sorted(set(paths(10,{10})))
    hosts=[(u,v) for u,v in combinations(range(10,20),2) if u//5==v//5 and not(A[u]&A[v])]
    pairs=0
    for e,f in combinations(hosts,2):
        if set(e)&set(f):continue
        hits={len(P) for P,I in circuits(20,base()+[e,f],{8,16}) if 25 in I and 26 in I}
        assert hits=={8,16}
        pairs+=1
    assert pairs==35
    (HERE/'prism_leaf.json').write_text(json.dumps(dict(T=T,hist=h,solutions=sol,rejected=reject,
            transit_costs=costs,disjoint_mate_pairs=pairs),indent=1)+'\n')

if __name__=='__main__':main()
