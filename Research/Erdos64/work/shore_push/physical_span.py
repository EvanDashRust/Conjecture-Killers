"""Test cycle-space generation by splitting physical binary flows into simple components."""
from collections import Counter
from pathlib import Path
import json
import random
import sys

from reciprocal_smooth import physical_edge_set


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def insertion(basis, v):
    temp = v
    while temp:
        p = temp.bit_length()-1
        if p not in basis:
            basis[p] = temp
            return True
        temp ^= basis[p]
    return False


def analyze(d):
    m = len(d['cols'])
    labels = d['xlabels'] + d['ylabels']
    edges = sorted(physical_edge_set(d))
    at = [0]*(2*m)
    for i,(u,v) in enumerate(edges):
        at[u] |= 1<<i
        at[v] |= 1<<i
    matebits = [1<<edges.index(e) for e in ((0,1),(m,m+1))]
    crossing = [i for i in range(len(edges)) if (1<<i) not in matebits]
    tensors = [sum(1<<(3*a+b) for a in bits(labels[u]) for b in bits(labels[v])) for u,v in edges]

    def components(mask):
        while mask:
            bit = mask & -mask
            i = bit.bit_length()-1
            start,v = edges[i]
            word = bit
            while v != start:
                step = (mask & at[v]) ^ bit
                assert step and step & (step-1) == 0
                u,w = edges[step.bit_length()-1]
                v = u^w^v
                word |= step
                bit = step
            mask ^= word
            yield word

    basis = {}
    flows = set()
    components_seen = set()
    # Every feasible tensor selector has its uniquely forced mate incidences.
    for t in range(512):
        mask = sum(1<<i for i in crossing if (t & tensors[i]).bit_count() % 2)
        if any((mask & at[v]).bit_count()%2 for v in [2,m+2]):
            continue
        for a,b,bit in ((0,1,matebits[0]),(m,m+1,matebits[1])):
            if (mask & at[a]).bit_count()%2:
                mask ^= bit
        if all((mask & star).bit_count()%2 == 0 for star in at):
            flows.add(mask)
    for f in sorted(flows):
        for c in components(f):
            components_seen.add(c)
            insertion(basis,c)
    maxrank = len(edges)-2*m+1  # connected donors
    stages = [len(basis)]
    witnesses = []

    def record():
        cands = sorted(c for c in components_seen if c & matebits[0] and c & matebits[1]
                       and c.bit_count() & (c.bit_count()-1) == 0)
        return [[u,v] for i in bits(cands[0]) for u,v in [edges[i]]] if cands else []

    witnesses.append(record())
    while len(basis) < maxrank:
        old = len(basis)
        vectors = [basis[p] for p in sorted(basis)]
        for i,u in enumerate(vectors):
            for v in [0]+vectors[:i]:
                for c in components(u^v):
                    components_seen.add(c)
                    insertion(basis,c)
        stages.append(len(basis))
        witnesses.append(record())
        if len(basis) == old:
            break
    pair_stages = stages[:]
    # A random spanning tree provides physical simple circuits as proposed targets.
    # Check by exact elimination that the CURRENT space can isolate each target.
    rng=random.Random(640036)
    additions=[]
    for iteration in range(80):
        if len(basis)==maxrank:
            break
        order=list(range(len(edges)))
        rng.shuffle(order)
        uf=list(range(2*m))
        forest=[[] for _ in uf]
        def find(v):
            while uf[v]!=v:
                uf[v]=uf[uf[v]]
                v=uf[v]
            return v
        chords=[]
        for i in order:
            u,v=edges[i]
            a,b=find(u),find(v)
            if a==b:
                chords.append(i)
            else:
                uf[a]=b
                forest[u].append((v,i))
                forest[v].append((u,i))
        prefix={0:0}
        queue=[0]
        for u in queue:
            for v,i in forest[u]:
                if v not in prefix:
                    prefix[v]=prefix[u]^(1<<i)
                    queue.append(v)
        assert len(prefix)==2*m
        for chord in chords:
            u,v=edges[chord]
            c=prefix[u]^prefix[v]^(1<<chord)
            trial=basis.copy()
            if not insertion(trial,c):
                continue
            projected={}
            for word in basis.values():
                z=word & c
                while z:
                    k=z.bit_length()-1
                    if k not in projected:
                        projected[k]=(z,word)
                        break
                    s,t=projected[k]
                    z^=s
                    word^=t
            z=c
            carrier=0
            while z and z.bit_length()-1 in projected:
                s,t=projected[z.bit_length()-1]
                z^=s
                carrier^=t
            if z:
                continue
            extracted=list(components(carrier))
            assert c in extracted
            components_seen.update(extracted)
            for h in extracted:
                if insertion(basis,h):
                    additions.append(dict(tree=iteration,chord=chord,carrier=hex(carrier),cycle=hex(h)))
            if len(basis)==maxrank:
                break
    stages.append(len(basis))
    witnesses.append(record())
    return dict(rank_bound=maxrank,distinct_physical_flows=len(flows),ranks=stages, pair_stages=pair_stages,
                exact_extractions=additions,
                numbers_of_marked_dyadic_witnesses_seen=dict(Counter(c.bit_count() for c in components_seen
                 if c&matebits[0] and c&matebits[1] and c.bit_count()&(c.bit_count()-1)==0)),
                first_marked_dyadic_each_stage=witnesses)


if __name__=='__main__':
    for name in sys.argv[1:]:
        source=Path(name)
        result=analyze(json.loads(source.read_text()))
        print(source.name,result['ranks'],result['rank_bound'],result['numbers_of_marked_dyadic_witnesses_seen'])
        source.with_name(source.stem+'_physical_span.json').write_text(json.dumps(result,indent=1)+'\n')
