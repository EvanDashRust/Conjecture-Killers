"""Local fork extensions for every eligible order <=7. Separate tree and volume tests."""
from collections import Counter
from itertools import combinations, pairwise, product
from random import Random
import networkx as nx


def edge(u,v):
    return tuple(sorted((u,v)))


def trial(r,e,g,h,cnt):
    t=r.copy()
    t.remove_edges_from([e,g,h])
    assert nx.number_connected_components(t)==2
    for source in e:
        a=nx.node_connected_component(t,source)
        b=set(r)-a
        x,=a.intersection(g)
        y,=b.intersection(g)
        u,=a.intersection(h)
        v,=b.intersection(h)
        q=[source] if len(a)==1 else nx.shortest_path(t.subgraph(a-{x}),source,u)
        right=nx.shortest_path(t.subgraph(b),v,y)
        assert q[-1]==u
        base=q+right
        assert nx.is_simple_path(r,base) and base[-1]==y
        assert x not in base or (x==source and len(a)==1)
        for left_cost,right_cost in product([0,1],repeat=2):
            if (x in e and not left_cost) or (y in e and not right_cost):
                continue
            # Check both identification and lead. Use a subdivided sibling as
            # a synthetic path. There is no minimum-degree assertion on it.
            left_port=("left",x) if left_cost else x
            right_port=("right",y) if right_cost else y
            route=q+[("sibling",i) for i in range(12)]+right
            if right_cost:
                route.append(right_port)
            assert len(set(route))==len(route)
            assert left_port not in route and route[-1]==right_port
            cnt["physical orientations"]+=1
        cnt["singleton source" if len(a)==1 else "nontrivial source"]+=1


def run_atlas(cnt):
    for r in nx.graph_atlas_g():
        if len(r)<4 or min(dict(r.degree()).values())<3 or nx.node_connectivity(r)<3:
            continue
        for e in {edge(*t) for t in r.edges()}:
            if any(r.degree(v)!=3 for v in e):
                continue
            cnt["markers"]+=1
            eligible=set(combinations(sorted(set(edge(*t) for t in r.edges())-{e}),2))
            t=r.copy()
            t.remove_edge(*e)
            for walk in nx.all_simple_paths(t,*e):
                seq=sorted(edge(*item) for item in pairwise(walk))
                eligible.difference_update(combinations(seq,2))
            seen=set()
            for g,h in eligible:
                assert g not in seen and h not in seen
                seen.update((g,h))
                cnt['incompatible']+=1
                trial(r,e,g,h,cnt)
                trial(r,e,h,g,cnt)


def test_encoding(rng,cnt):
    # Generate an abstract price tree. Large children have the only branching
    # bit. Each skipped sibling is charged against a single path length.
    root=200
    cutoff=8
    todo=[((),root,{},'',0)]
    traces=set()
    while todo:
        walk,p,records,bits,charge=todo.pop()
        depth=len(walk)
        code=(depth,tuple(sorted(records.items())),bits)
        assert code not in traces
        traces.add(code)
        assert charge>=len(bits)*(cutoff+1)/2
        if p<=cutoff:
            continue
        new=[rng.randint(1,p//2) for _ in range(rng.randrange(4))]
        heavy=rng.randrange(3)
        new += [rng.randrange(p//2+1,p) for _ in range(heavy)]
        for i,w in enumerate(new):
            if 2*w<=p:
                key=p.bit_length()-1
                # Dyadic bands [b,2b) are equivalent for the encoding.
                assert key not in records
                rec=records | {key:(depth,i)}
                todo.append((walk+(i,),w,rec,bits,charge))
            elif heavy==2:
                todo.append((walk+(i,),w,records,bits+str(int(i==len(new)-1)),charge+new[-1 if i==len(new)-2 else -2]))
            else:
                todo.append((walk+(i,),w,records,bits,charge))
    cnt["decoded"]+=len(traces)


if __name__=='__main__':
    cnt=Counter()
    run_atlas(cnt)
    rng=Random(640051)
    for i in range(140):
        test_encoding(rng,cnt)
    print("Cubic-ended markers, all joint-traversal failures, both choices and both entries.")
    print(sorted(cnt.items()))
