"""The four marked cubic graphs from each direction of the 16+16 type table."""
from collections import Counter
from itertools import combinations, product
import json
from socket_switch_ball import HERE
from mutual_realize import rank


def reachable(adj,s,skip=frozenset()):
    seen={s}
    q=[s]
    for u in q:
        for v in adj[u]:
            if v not in skip and v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def bipartite(adj):
    side={}
    for s in adj:
        if s in side:
            continue
        q=[s]
        side[s]=0
        for u in q:
            for v in adj[u]:
                if v in side:
                    if side[v]==side[u]:
                        return False
                else:
                    side[v]=1-side[u]
                    q.append(v)
    return True


def audit(cols,xl,yl):
    m=len(cols)
    act={u for u in range(3,m) if xl[u] in (1,2,5,6)}
    ends=[[u for u in sorted(act) if v in cols[u]] for v in range(m)]
    (t,), (s,) = ends[:2]
    f=sorted((t,s))
    links=ends[2:]+[f]
    if len(set(map(tuple,links)))<len(links):
        return {"parallel":True}
    L={u:set() for u in act}
    for u,v in links:
        L[u].add(v)
        L[v].add(u)
    three=all(len(reachable(L,min(act-{x,y}),{x,y}))==len(act)-2
              for x,y in combinations(act,2))
    cases=[]
    for g,h in product(cols[0],cols[1]):
        # Use negative indices for the two new subdivision nodes.
        K={u:vs.copy() for u,vs in L.items()}
        for edge,z in ((g,-1),(h,-2)):
            a,b=ends[edge]
            K[a].remove(b)
            K[b].remove(a)
            K[z]={a,b}
            K[a].add(z)
            K[b].add(z)
        K[t].remove(s)
        K[s].remove(t)
        balanced=bipartite(K)
        K[-1].add(-2)
        K[-2].add(-1)
        lengths=set()
        def visit(u,seen,marked):
            if u==s:
                if marked:
                    lengths.add(len(seen))
                return
            for v in K[u]-seen:
                visit(v,seen|{v},marked or {u,v}=={-1,-2})
        visit(t,{t},False)
        if three:
            assert (len({k%2 for k in lengths})==1)==balanced
        cases.append(dict(sockets=[g,h],socket_labels=[yl[g],yl[h]],
                          balanced=balanced,lengths=sorted(lengths),
                          dyadic=sorted(l for l in lengths if l>=4 and not l&(l-1))))
    return dict(three_connected=three,cases=cases)


def main():
    base=json.loads((HERE/"mutual_realization.json").read_text())
    full=json.loads((HERE/"socket_table_full.json").read_text())
    swaps=full["switches"]
    initial=[sum(1<<v for v in c) for c in base["cols"]]
    rows=[]
    counts=Counter()
    for word in range(1<<len(swaps)):
        masks=initial.copy()
        for i,((a,v),(b,w)) in enumerate(swaps):
            if word>>i&1:
                masks[a]^=1<<v|1<<w
                masks[b]^=1<<v|1<<w
        if rank(masks)!=len(masks) or any((x&y).bit_count()>1 for x,y in combinations(masks,2)):
            continue
        cols=[[v for v in range(len(masks)) if m>>v&1] for m in masks]
        transpose=[[u for u,c in enumerate(cols) if v in c] for v in range(len(cols))]
        result=[audit(cols,base["xlabels"],base["ylabels"]),
                audit(transpose,base["ylabels"],base["xlabels"])]
        for r in result:
            if r.get("three_connected"):
                counts[str(tuple(bool(c["dyadic"]) for c in r["cases"]))]+=1
        rows.append(dict(word=word,orientations=result))
    return dict(square_free_invertible=len(rows),three_connected_counts=counts,graphs=rows)


if __name__=="__main__":
    print(json.dumps(main()))
