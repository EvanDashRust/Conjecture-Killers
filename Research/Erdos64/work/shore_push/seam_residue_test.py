"""Puncture the archived square-free 56-site cubic incidence graph and check all three physical decoders."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from reciprocal_check import bfs, expand, four_demands, inverse, two_mate_cycle

HERE=Path(__file__).resolve().parent


def solve_unit(inc,z):
    inv=inverse(inc)
    return {i for i,row in enumerate(inv) if row>>z & 1}


def study():
    base=json.loads((HERE.parent/'terminal_spectra/coherence_test.json').read_text())
    edges=list(map(tuple,base['edges']+base['removed']))
    assert len(edges)==len(set(edges))==84
    m=28
    labs=[1+i//4 for i in range(m)]
    ys=[{x for x,y in edges if y==i} for i in range(m)]
    xs=[{y for x,y in edges if x==i} for i in range(m)]
    for neighborhoods in (ys,xs):
        for ns in neighborhoods:
            a,b,c=sorted(ns)
            assert labs[a]^labs[b]^labs[c]==0 and len({labs[a],labs[b],labs[c]})==3
    counts=Counter()
    examples={}
    for removed in combinations(sorted(edges),3):
        x,y=zip(*removed)
        r=[labs[j] for j in x]
        q=[labs[j] for j in y]
        v=r[0]^r[1]^r[2]
        if not v or not q[0]^q[1]^q[2] or len(set(r))!=3 or len(set(q))!=3:
            continue
        u=[next((a for a in ys[j] if labs[a]==v),None) for j in y]
        if None in u:
            continue
        h=len(set(u))
        counts[h]+=1
        if h in examples:
            continue
        inc=[sorted(ns-{a for a,j in removed if j==i}) for i,ns in enumerate(ys)]
        # Independently solve in the actual punctured incidence matrix for each intended long arm.
        decoders=[]
        for k in range(3):
            w,=set(inc[y[k]])-{u[k]}
            assert labs[w]==v^r[k]
            selected=solve_unit(inc,w)
            assert selected & set(y)==set(y)-{y[k]}
            links=[]
            for a in range(m):
                ends=sorted(j for j in selected if a in inc[j])
                if a==w:
                    assert len(ends)==1
                    z,=ends
                elif ends:
                    assert len(ends)==2
                    links.append([*ends,a])
            degree=Counter(j for s,t,_ in links for j in [s,t])
            deficient=set(y)-{y[k]}|{z}
            assert len(deficient)==3 and all(degree[j]==3-(j in deficient) for j in selected)
            assert len({(s,t) for s,t,_ in links})==len(links)
            assert len({a for _,_,a in links})==len(links)
            assert z not in y and w not in [a for _,_,a in links]
            decoders.append(dict(long_index=k,branch_count=len(selected),normal_routes=links,long_tail=[z,w,y[k]]))
        examples[h]=dict(removed=removed,residues=r,dual=q,common_label=v,contacts=u,decoders=decoders)
    assert counts=={2:384,3:384}
    return dict(count_by_distinct_common_sites=counts,examples=examples)


def sew(data):
    base=json.loads((HERE.parent/'terminal_spectra/coherence_test.json').read_text())
    all_edges=set(map(tuple,base['edges']+base['removed']))
    h=28
    m=2*h
    left=data['examples'][3]['removed']
    right=data['examples'][2]['removed']
    raw={(x,y) for x,y in all_edges-set(left)}
    raw.update((h+y,h+x) for x,y in all_edges-set(right))
    raw.update((h+v,u) for (_,u),(_,v) in zip(left,right))
    for i in range(3):
        for j in range(3):
            xports=[u for u,_ in left]
            yports=[h+u for u,_ in right]
            xports.append(xports.pop(i))
            yports.append(yports.pop(j))
            order_x=xports+[x for x in range(m) if x not in xports]
            order_y=yports+[y for y in range(m) if y not in yports]
            cols=[sorted(order_y.index(y) for u,y in raw if x==u) for x in order_x]
            rows=[[a for a,c in enumerate(cols) if b in c] for b in range(m)]
            if set(cols[0])&set(cols[1]) or set(rows[0])&set(rows[1]):
                continue
            graph=[{m+y for y in c} for c in cols]+list(map(set,rows))
            demands=four_demands(graph,m)
            if not demands:
                continue
            result=dict(cols=cols,order_x=order_x,order_y=order_y,demands=demands)
            for key,inc in [('ylabels',cols),('xlabels',rows)]:
                inv=inverse(inc)
                labels=[sum(((inv[i]>>j)&1)<<i for i in range(3)) for j in range(m)]
                assert set(labels)==set(range(1,8)) and len(set(labels[:3]))==3
                assert len({labels[0]^labels[1],labels[2]})==2
                result[key]=labels
                result[key+'_expansion']=expand(inc,labels)
            assert all(len({*x}&{*y})<=1 for i,x in enumerate(cols) for y in cols[:i])
            ds=two_mate_cycle(graph,m,16) or two_mate_cycle(graph,m,32)
            result['two_mate_cycle']=ds
            c8=None
            for u in range(m):
                for v in graph[u]:
                    path=bfs(graph,u,v,del_edge=(u,v))
                    if len(path)==8:
                        c8=path
                        break
                if c8:
                    break
            result['crossing_witness']=c8
            assert c8 and ds
            return result
    raise RuntimeError('no triangle-free compatible choices among the nine')


if __name__=='__main__':
    data=study()
    data['sewn']=sew(data)
    (HERE/'seam_residue_test.json').write_text(json.dumps(data,indent=1)+'\n')
    print(data['count_by_distinct_common_sites'])
    for k,v in data['examples'].items():
        print(k,v['removed'],[r['branch_count'] for r in v['decoders']])
    print('sewn expansion',data['sewn']['xlabels_expansion'],data['sewn']['ylabels_expansion'])
