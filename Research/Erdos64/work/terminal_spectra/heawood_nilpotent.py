"""Normal-relator consequences forced by the dyadic-charge nilpotent dumbbells."""
from collections import Counter
from pathlib import Path
import json
from heawood_rectangles import configurations

HERE=Path(__file__).resolve().parent


def maximal_independent_sets(g):
    vertices=set(g)
    comp={v:vertices-g[v]-{v} for v in g}
    def visit(chosen,P,X):
        if not(P|X):
            yield tuple(sorted(chosen))
            return
        u=max(P|X,key=lambda v:(len(P&comp[v]),v))
        for v in sorted(P-comp[u]):
            yield from visit(chosen|{v},P&comp[v],X&comp[v])
            P.remove(v)
            X.add(v)
    yield from visit(set(),vertices,set())


def freely(word):
    out=[]
    for v in word:
        if out and out[-1]==-v:
            out.pop()
        else:
            out.append(v)
    return tuple(out)


def inv(word):
    return tuple(-i for i in reversed(word))


def cycle_word(c,chords):
    word=[]
    for a,b in zip(c,c[1:]+c[:1]):
        edge=tuple(sorted((a,b)))
        if edge in chords:
            word.append((chords.index(edge)+1)*(1 if a<b else -1))
    return freely(word)


def eliminate(words,eight):
    original=[(i,) for i in range(1,9)]
    steps=[]
    while True:
        options=[(len(w),k,j) for k,w in enumerate(words) for j,x in enumerate(w)
                 if sum(abs(z)==abs(x) for z in w)==1]
        if not options:
            break
        _,k,j=min(options)
        w=words[k]
        v=w[j]
        replacement=freely(inv(w[:j])+inv(w[j+1:])) if v>0 else freely(w[j+1:]+w[:j])
        steps.append([abs(v),replacement])
        def sub(w):
            out=[]
            for a in w:
                out.extend(replacement if a==abs(v) else inv(replacement) if a==-abs(v) else (a,))
            return freely(out)
        words=[sub(u) for u in words]
        eight=[sub(u) for u in eight]
        original=[sub(u) for u in original]
        assert not words[k]
    active={abs(v) for w in original for v in w}
    return steps,words,eight,active


def main():
    d=configurations()
    g={i:set() for i,c in enumerate(d['cycles']) if len(c)==6}
    for i,j,_ in d['configurations']:
        g[i].add(j)
        g[j].add(i)
    words=[cycle_word(c,d['chords']) for c in d['cycles']]
    eight=[w for w,c in zip(words,d['cycles']) if len(c)==8]
    stats=Counter()
    records=[]
    for S in maximal_independent_sets(g):
        forced=sorted(set(g)-set(S))
        steps,relators,reduced,active=eliminate([words[i] for i in forced],eight)
        zero=next((i for i,w in enumerate(reduced) if not w),None)
        kind='zero C8' if zero is not None else 'cyclic' if len(active)<=1 else 'residual'
        stats[kind]+=1
        records.append(dict(allowed=S,steps=steps,type=kind,zero=zero,active=sorted(active),
                            residual=[w for w in relators if w]))
    print(dict(stats),Counter((len(r['active']),r['type']) for r in records))
    print('example residual', next((r for r in records if r['type']=='residual'),None))
    (HERE/'heawood_nilpotent.json').write_text(json.dumps(dict(stats=stats,records=records),
        separators=(',',':'))+'\n')


if __name__=='__main__':
    main()
