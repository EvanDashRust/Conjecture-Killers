"""Independent check of the reciprocal obstruction and exact rooted projection on its donor."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import or_,xor
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def solve(columns,rhs):
    # Augmented equations with variables as columns, reduced row by row.
    n=len(columns)
    equations=[sum((1<<i) for i,c in enumerate(columns) if j in c)|
               (((rhs>>j)&1)<<n) for j in range(n)]
    for i in range(n):
        pivot=next(j for j in range(i,n) if equations[j]>>i&1)
        equations[i],equations[pivot]=equations[pivot],equations[i]
        for j in range(n):
            if j!=i and equations[j]>>i&1:equations[j]^=equations[i]
    return [row>>n for row in equations]


def path_records(adj,u,v):
    def dfs(path):
        if path[-1]==v:
            yield path
            return
        for w in adj[path[-1]]:
            if w not in path:yield from dfs(path+[w])
    result={}
    for p in dfs([u]):result.setdefault(len(p)-1,p)
    return result


def main():
    donor=json.loads((HERE/'mutual_realization.json').read_text())
    cols=donor['cols']
    m=len(cols)
    rows=[[i for i,c in enumerate(cols) if j in c] for j in range(m)]
    B=[{m+y for y in c} for c in cols]+[set(row) for row in rows]
    checks={}
    for name,inc,labs in [('Y',cols,donor['ylabels']),('X',rows,donor['xlabels'])]:
        assert [len(c) for c in inc]==[2]*3+[3]*(m-3)
        assert all(len(set(a)&set(b))<=1 for a,b in combinations(inc,2))
        assert set(labs)==set(range(1,8)) and [i for i,l in enumerate(labs) if l==3]==[0,1]
        assert [reduce(xor,(labs[j] for j in c)) for c in inc]==[1,2,4]+[0]*(m-3)
        inv=[solve(inc,1<<j) for j in range(m)]
        assert [[v[i] for i in range(3)] for v in inv[:3]]==[[1,1,0],[1,1,0],[0,0,1]]
        projected=[sum(v[i]<<i for i in range(3)) for v in inv]
        assert projected==labs
        opposite=[tuple(sorted(labs[j] for j in inc[i])) for i in (0,1)]
        assert opposite==[(4,5),(4,6)]
        # The zero bit at the other row cannot be repaired using two selected hits.
        for j,k in ((0,1),(1,0)):
            assert all(not inv[j][i] for i,c in enumerate(inc) if k in c)
        regular=[sum(1<<j for j in c) for c in inc[3:]]
        slack=min(reduce(or_,part).bit_count()-s for s in range(2,len(regular)+1)
                  for part in combinations(regular,s))
        checks[name]=dict(expansion_surplus=slack)
    selected=[i for i,l in enumerate(donor['ylabels']) if l&4]
    route={}
    adj={i:set() for i in selected}
    end=None
    for i,c in enumerate(cols):
        hits=sorted(set(c)&set(selected))
        if i==2:
            end,=hits
            continue
        if hits:
            u,v=hits
            assert (u,v) not in route
            route[u,v]=i
            adj[u].add(v);adj[v].add(u)
    assert end!=2 and set(i for i,ns in adj.items() if len(ns)==2)=={2,end}
    assert all(len(ns) in (2,3) for ns in adj.values())
    src=path_records(adj,2,end)
    lift={}
    for d,pr in src.items():
        physical=[]
        for a,b in zip(pr,pr[1:]):physical.extend([m+a,route[tuple(sorted((a,b)))]])
        physical.extend([m+pr[-1],2])
        assert len(physical)==2*d+2 and len(set(physical))==len(physical)
        assert all(b in B[a] for a,b in zip(physical,physical[1:]))
        lift[2*d+1]=physical
    square_or_oct=None
    for i in range(2*m):
        def find(vs):
            if len(vs)==8:
                return vs if i in B[vs[-1]] else None
            for w in B[vs[-1]]:
                if w<=i or w in vs:continue
                cycle=find(vs+[w])
                if cycle:return cycle
        square_or_oct=find([i])
        if square_or_oct:break
    dyad=[(a,b) for a in src for b in src if ((a+b+2)&(a+b+1))==0]
    out=dict(checks=checks,order_per_class=m,exposed_Y_terminal=2,stub_neighbor=end,
             routed_spectrum=sorted(src),exact_rooted_lifts=lift,crossing_octagon=square_or_oct,
             two_copy_winding_options=dyad)
    if dyad:
        a,b=dyad[0]
        p,q=lift[2*a+1],lift[2*b+1]
        whole=p+[v+2*m for v in q]
        seam={(2,2*m+m+2),(m+2,2*m+2)}
        def physical_edge(i,j):
            if i//(2*m)==j//(2*m):return j%(2*m) in B[i%(2*m)]
            return tuple(sorted((i,j))) in seam
        assert all(physical_edge(i,j) for i,j in zip(whole,whole[1:]+whole[:1]))
        assert len(set(whole))==len(whole)==2*(a+b+2)
        out['physical_two_copy_cycle']=whole
    (HERE/'verify_mutual.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['checks'], 'routed spectrum',sorted(src),'physical crossing',square_or_oct,
          'two-copy physical winding',len(out.get('physical_two_copy_cycle',[])))


if __name__=='__main__':
    main()
