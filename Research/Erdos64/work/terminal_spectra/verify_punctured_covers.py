"""Projective K4 certificates for three deletions and a complete double-cover check for four."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


def pairs(c):
    return zip(c, c[1:]+c[:1])


def base():
    # p1,...,p7 have indices 0,...,6; n1,...,n7 have indices 7,...,13.
    edges = [(p-1,n+6) for p in range(1,8) for n in range(1,8) if (p&n).bit_count()%2==0]
    cycles, quads = [], []
    for missing in range(1,8):
        points = [p for p in range(1,8) if (p&missing).bit_count()%2]
        group = []
        for order in permutations(points):
            if order[0] != min(points) or order[1] > order[3]:
                continue
            c = []
            for p,q in pairs(order):
                n, = [v for v in range(1,8) if ((p&v).bit_count()%2,(q&v).bit_count()%2)==(0,0)]
                c.extend((p-1,n+6))
            assert len(set(c)) == 8
            group.append(len(cycles))
            cycles.append(tuple(c))
        assert len(group)==3
        quads.append(group)
    masks = [sum(1<<edges.index(tuple(sorted(edge))) for edge in pairs(c)) for c in cycles]
    dual_groups = []
    for missing in range(1,8):
        available = {n+6 for n in range(1,8) if (n&missing).bit_count()%2}
        group = [i for i,c in enumerate(cycles) if set(c[1::2])==available]
        assert len(group)==3
        dual_groups.append(group)
    for a,b,c in quads+dual_groups:
        assert masks[a]^masks[b]^masks[c] == 0
    return edges,cycles,quads+dual_groups


def three(cycles, groups):
    counts = Counter()
    for deleted in combinations_with_replacement(range(14),3):
        hits = [sum(v in c for v in deleted) for c in cycles]
        if 0 in hits:
            counts['avoided']+=1
        else:
            assert any(all(hits[i]==1 for i in g) for g in groups)
            counts['three_circuit_parity']+=1
    return dict(counts)


def lifted_base_cycles(cycles, edge_num, sign):
    result=[]
    for c in cycles:
        position=0
        vertices=[]
        for v,w in pairs(c):
            vertices.append(2*v+position)
            position ^= sign>>edge_num[tuple(sorted((v,w)))]&1
        mask=sum(1<<v for v in vertices)
        other=sum(1<<(v^1) for v in vertices)
        if position:
            result.append(mask|other)
        else:
            result.extend((mask,other))
    return result


def remaining_lengths(adj, deleted):
    lengths=set()
    for a in range(len(adj)):
        if a in deleted:continue
        def walk(v,path):
            for w in adj[v]:
                if w==a and len(path)>=3 and path[1]<v:
                    lengths.add(len(path))
                elif w>a and w not in deleted and w not in path:
                    walk(w,path+[w])
        walk(a,[a])
    return sorted(lengths)


def four(edges, cycles):
    index={e:i for i,e in enumerate(edges)}
    reached={0};tree=set()
    while len(reached)<14:
        for i,(u,v) in enumerate(edges):
            if (u in reached)!=(v in reached):
                tree.add(i);reached.update((u,v))
    free=sorted(set(range(len(edges)))-tree)
    assert len(free)==8
    deletion_sets=list(combinations(range(28),4))
    answer={}; stats=Counter()
    for code in range(1<<len(free)):
        sign=sum(((code>>j)&1)<<e for j,e in enumerate(free))
        lifted=lifted_base_cycles(cycles,index,sign)
        full=(1<<len(lifted))-1
        kill=[sum((1<<i) for i,m in enumerate(lifted) if m>>v&1) for v in range(28)]
        hits=[D for D in deletion_sets if kill[D[0]]|kill[D[1]]|kill[D[2]]|kill[D[3]]==full]
        stats['base_hittings']+=len(hits)
        if hits:
            stats['covers_with_base_hitting']+=1
        # One actual graph checks its whole cycle spectrum. For the full census
        # an additional 16-cycle, visible by the same direct search, is enough.
        if hits:
            adj=[[] for _ in range(28)]
            for i,(u,v) in enumerate(edges):
                for k in (0,1):
                    x,y=2*u+k,2*v+(k^((sign>>i)&1))
                    adj[x].append(y);adj[y].append(x)
            for D in hits:
                if 'no_surviving_dyadic' in answer: break
                spec=remaining_lengths(adj,set(D))
                record=dict(negative_flags=[edges[i] for i in range(len(edges)) if sign>>i&1],
                            deleted=[divmod(v,2) for v in D],cycle_lengths=spec)
                if not answer: answer['no_surviving_base_lift']=record
                if set(spec).isdisjoint((4,8,16)):
                    answer['no_surviving_dyadic']=record
    return dict(stats),answer


def main():
    edges,cycles,groups=base()
    a=three(cycles,groups)
    print('three deletions:',a,flush=True)
    b,witness=four(edges,cycles)
    result=dict(three=a,four_double_base_totals=b,witness=witness)
    print(json.dumps(result,indent=1),flush=True)
    (HERE/'verify_punctured_covers.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__=='__main__':
    main()
