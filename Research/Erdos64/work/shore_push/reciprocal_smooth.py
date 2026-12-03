"""Replay every Fano-preserving regular smoothing of a fixed reciprocal pole."""

from collections import Counter
import argparse
from itertools import permutations, product
import json
from pathlib import Path

from nine_square_voltage import kernel


def smooth(d):
    cols=d['cols']; m=len(cols); label=d['xlabels']+d['ylabels']
    adj={x:{m+y for y in ys} for x,ys in enumerate(cols)}
    adj.update({m+y:{x for x,ys in enumerate(cols) if y in ys} for y in range(m)})
    sides=[set(range(m)),set(range(m,2*m))]
    ports=[]; delsites=set(); swaps=[]; tails=[]
    for side in sides:
        rare={u for u in side if label[u]==3}
        old={u for u in side if any(label[w]==3 for w in adj[u])}
        bspec={label[u]:u for u in old if label[u] in (5,6)}
        c1,= [u for u in old if label[u]==4 and any(label[w]==1 for w in adj[u])]
        c2,= [u for u in old if label[u]==4 and any(label[w]==5 for w in adj[u])]
        c0,= [u for u in side if label[u]==4 and len(adj[u])==2]
        ports.append((c1,c2,c0))
        delsites.update(rare|set(bspec.values()))
        swaps.append(([next(w for w in adj[c1] if label[w]==p) for p in (1,2)],
                      [next(w for w in adj[c2] if label[w]==p) for p in (5,6)]))
        tails.append({(b,label[w]):w for b,u in bspec.items() for w in adj[u] if label[w] in (5,6)})
    base={u:ws-delsites for u,ws in adj.items() if u not in delsites}
    def edge(graph,u,v,add=True):
        if add:
            assert v not in graph[u];graph[u].add(v);graph[v].add(u)
        else:graph[u].remove(v);graph[v].remove(u)
    for (a,b),v in tails[0].items():
        u=tails[1][b,a]
        assert (u in delsites)==(v in delsites)
        if u not in delsites:edge(base,u,v)
    for i,j in product(range(2),repeat=2):
        graph={u:ws.copy() for u,ws in base.items()}
        for k,perm in enumerate((i,j)):
            c1,c2,_=ports[k]; aa,bb=swaps[k]
            w,z=aa[1-perm],bb[perm]
            edge(graph,c1,w,False);edge(graph,c2,z,False)
            edge(graph,c1,z);edge(graph,c2,w)
        for matching in permutations(ports[1]):
            fixed={u:ws.copy() for u,ws in graph.items()}
            for u,v in zip(ports[0],matching):edge(fixed,u,v)
            for u,ws in fixed.items():
                ls=sorted(label[w] for w in ws)
                assert len(ls)==3 and ls[0]^ls[1]^ls[2]==0 and 3 not in ls
                assert len({0 if p in (1,2) else 1 if p in (5,6) else 2 for p in ls})==3
            yield fixed


def physical_edge_set(d):
    m=len(d['cols'])
    return {(x,m+y) for x,ys in enumerate(d['cols']) for y in ys}|{(0,1),(m,m+1)}


def smoothing_records(d):
    """Yield complete smoothed edges and physical edits; IDs X=x,Y=m+y match donor readers."""
    m=len(d['cols']); physical=physical_edge_set(d); full=set(range(2*m))
    for index,graph in enumerate(smooth(d)):
        edges={(u,v) for u,ws in graph.items() for v in ws if u<v}
        removed=physical-edges;added=edges-physical
        yield dict(index=index, c_pair_orders=[index//12,(index//6)%2], c_matching_index=index%6,
                   deleted_sites=sorted(full-set(graph)), changed_sites=sorted({x for e in removed|added for x in e}),
                   removed_physical_edges=sorted(removed), added_edges=sorted(added), smoothed_edges=sorted(edges))


def analyze(path, output=None):
    d=json.loads(path.read_text());m=len(d['cols']);results=Counter()
    records=list(smoothing_records(d))
    assert len(records)==len({tuple(v['smoothed_edges']) for v in records})==24
    physical=physical_edge_set(d)
    for rec in records:
        graph={v:set() for v in range(2*m) if v not in rec['deleted_sites']}
        assert physical-set(rec['removed_physical_edges'])|set(rec['added_edges'])==set(rec['smoothed_edges'])
        for x,y in rec['smoothed_edges']:
            graph[x].add(y);graph[y].add(x)
        left=sorted(u for u in graph if u<m);right=sorted(u for u in graph if u>=m)
        pos={v:i for i,v in enumerate(right)}
        mat=[sum(1<<pos[w] for w in graph[u]) for u in left]
        rec['binary_corank']=len(kernel(mat));results[rec['binary_corank']]+=1
    if output:
        output.write_text(json.dumps({'donor':path.name,'shore_size':m,'smoothings':records},separators=(',',':'))+'\n')
    print(path.name,'smoothed coranks',sorted(results.items()))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('donors',type=Path,nargs='+');ap.add_argument('--out',type=Path)
    args=ap.parse_args()
    if args.out and len(args.donors)!=1:ap.error('--out accepts one donor')
    for path in args.donors:analyze(path,args.out)
