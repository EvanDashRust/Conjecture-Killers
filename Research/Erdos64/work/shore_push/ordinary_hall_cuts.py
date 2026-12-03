"""Find genuine Hall obstructions after four specified socket deletions."""
from itertools import combinations, product
import json
from ordinary_socket_minors import HERE


def obstruction(cols, xs, ys):
    free=set(ys)
    owner={}
    for start in xs:
        queue=[start]
        prev={start:None}
        from_x={}
        found=None
        for u in queue:
            for v in cols[u]:
                if v not in free or v in from_x:
                    continue
                from_x[v]=u
                if v not in owner:
                    found=v
                    break
                other=owner[v]
                if other not in prev:
                    queue.append(other)
                    prev[other]=v
            if found is not None:
                break
        if found is None:
            S=set(queue)
            N=set.union(*(set(cols[u]) for u in S)) & free
            assert len(N)<len(S)
            return sorted(S),sorted(N)
        while found is not None:
            u=from_x[found]
            owner[found]=u
            found=prev[u]
    return None


def check(token, all_pairs=False):
    data=json.loads((HERE/token).read_text())
    cols=data["cols"]
    sites=set(range(3,len(cols)))
    rows=[{u for u,c in enumerate(cols) if v in c} for v in range(len(cols))]
    xs=[sorted(rows[i],key=lambda u:data["xlabels"][u]!=4) for i in (0,1)]
    ys=[sorted(cols[i],key=lambda v:data["ylabels"][v]!=4) for i in (0,1)]
    sockets={}
    for e0,e1,f0,f1 in product(range(2),repeat=4):
        x=(xs[0][f0],xs[1][f1])
        y=(ys[0][e0],ys[1][e1])
        if obs:=obstruction(cols,sites-set(x),sites-set(y)):
            sockets[''.join(map(str,(e0,e1,f0,f1)))]=obs
    result=dict(source=token,failed_sockets=sockets)
    if all_pairs:
        totals={}
        examples={}
        for x,y in product(combinations(sorted(sites),2),repeat=2):
            left=sites-set(x)
            right=sites-set(y)
            if obs:=obstruction(cols,left,right):
                isolated=any(not set(cols[u]) & right for u in left) or any(not rows[v]&left for v in right)
                key="isolated" if isolated else "nontrivial"
                totals[key]=totals.get(key,0)+1
                examples.setdefault(key,dict(x=x,y=y,hall=obs))
        result.update(all_pair_failures=totals,examples=examples)
    return result


if __name__=="__main__":
    for name in ("mutual_realization.json","second_palette_64461.json",
                 "second_palette_64522.json","mutual_girth10.json"):
        print(json.dumps(check(name,name=="mutual_realization.json")))
