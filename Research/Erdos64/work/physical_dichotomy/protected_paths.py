"""Test whether the two return arms at each protected unit link of the
genuine hard cut can themselves implement an exact two-step change. Paths
are physical, internally disjoint, and avoid the chosen unit edge.
"""
import json
from itertools import combinations
from prisms import HERE,physical


def main():
    data=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    seed=data['shape']['seed']
    _,adj,_,routes=physical(seed*2)
    rows=[]
    for r in routes:
        if len(r)!=2:continue
        a,b=r
        paths=[]
        def dfs(v,p,used):
            if v==b:
                paths.append((len(p)-1,frozenset(p[1:-1]),p));return
            for u in sorted(adj[v]-used):
                if v==a and u==b:continue
                dfs(u,p+[u],used|{u})
        dfs(a,[a],{a})
        rs=set()
        obstruction=None
        for (p,x,px),(q,y,py) in combinations(paths,2):
            if x&y:continue
            rs.add(tuple(sorted((p,q))))
            if p%4==q%4==1 and abs(p-q)>2 and p!=q and obstruction is None:
                obstruction=[px,py]
        rows.append(dict(unit=r,disjoint_length_pairs=sorted(rs),has_two_step=any(q-p==2 for p,q in rs),
                         adverse_theta=obstruction))
    print('units',len(rows),'two_step',sum(x['has_two_step'] for x in rows),
          'bad designs',sum(x['adverse_theta'] is not None for x in rows))
    print('unit links with no disjoint pair differing by two',[x['unit'] for x in rows if not x['has_two_step']])
    (HERE/'protected_paths.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')


if __name__=='__main__':main()
