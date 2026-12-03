"""Enumerate a specified type-preserving switch ball of the 16+16 reciprocal model."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse
import json

from marked_dimer_polynomial import physical_check, matching_check
from mutual_realize import rank


HERE = Path(__file__).resolve().parent


def steps(cols,xlab,ylab):
    masks = [sum(1<<v for v in c) for c in cols]
    for a,b in combinations(range(len(cols)),2):
        if xlab[a]!=xlab[b]:
            continue
        for v in cols[a]:
            for w in cols[b]:
                if v==w or ylab[v]!=ylab[w] or w in cols[a] or v in cols[b]:
                    continue
                x,y = masks[a]^(1<<v)^(1<<w), masks[b]^(1<<v)^(1<<w)
                if any(max((x&u).bit_count(),(y&u).bit_count())>1
                       for i,u in enumerate(masks) if i not in (a,b)):
                    continue
                altered = masks.copy()
                altered[a],altered[b] = x,y
                if rank(altered)!=len(cols):
                    continue
                yield tuple(tuple(i for i in range(len(cols)) if mask>>i&1)
                            for mask in altered),(a,v,b,w)


def check(radius):
    data=json.loads((HERE/"mutual_realization.json").read_text())
    start=tuple(tuple(c) for c in data["cols"])
    seen={start}
    layer={start:[]}
    rows=[]
    counterexamples={}
    for depth in range(radius+1):
        stats=Counter()
        following={}
        for cols,history in layer.items():
            out=physical_check(cols,16,True)
            dyadics={8,16}
            physical=dyadics.intersection(out["cycles"])
            conformal=dyadics.intersection(out["conformal"])
            scalar=dyadics.intersection(out["odd_lengths"])
            assert scalar<=conformal<=physical
            status=(bool(physical),bool(conformal),bool(scalar))
            stats[str(tuple(map(int,status)))]+=1
            failed=[]
            if conformal-scalar and not scalar:
                failed.append("no_odd_dyadic")
            if physical-conformal and not conformal:
                failed.append("no_conformal_dyadic")
            if physical and min(physical) not in conformal:
                failed.append("first_dyadic_not_conformal")
            for key in failed:
                if key not in counterexamples:
                    independent=matching_check(cols)
                    assert set(independent["odd_lengths"]) & dyadics==scalar
                    counterexamples[key]=dict(switches=history,cols=cols,result=out,matchings=independent)
            if depth<radius:
                for alt,sw in steps(cols,data["xlabels"],data["ylabels"]):
                    if alt not in seen:
                        following[alt]=history+[sw]
                        seen.add(alt)
        rows.append(dict(depth=depth,states=len(layer),counts=stats))
        layer=following
    return dict(base="mutual_realization.json",radius=radius,layers=rows,witnesses=counterexamples)


def full_table():
    from collections import defaultdict
    data=json.loads((HERE/"mutual_realization.json").read_text())
    base=[sum(1<<v for v in c) for c in data["cols"]]
    blocks=defaultdict(list)
    for u,c in enumerate(data["cols"]):
        for v in c:
            blocks[data["xlabels"][u],data["ylabels"][v]].append((u,v))
    assert max(map(len,blocks.values()))==2
    swaps=[z for z in blocks.values() if len(z)==2]
    assert len(swaps)==13
    counts=Counter()
    examples={}
    for word in range(1<<len(swaps)):
        masks=base.copy()
        for i,((a,v),(b,w)) in enumerate(swaps):
            if word>>i&1:
                masks[a]^=1<<v|1<<w
                masks[b]^=1<<v|1<<w
        if rank(masks)!=len(masks):
            continue
        counts["invertible"]+=1
        if any((x&y).bit_count()>1 for x,y in combinations(masks,2)):
            continue
        counts["square_free_invertible"]+=1
        cols=[[y for y in range(len(masks)) if x>>y&1] for x in masks]
        out=physical_check(cols,16,True)
        powers={8,16}
        hits=[powers.intersection(out[k]) for k in ("cycles","conformal","odd_lengths")]
        typ=str(tuple(sum(z) for z in hits))
        counts[typ]+=1
        if typ not in examples:
            independent=matching_check(cols)
            assert powers.intersection(independent["odd_lengths"])==hits[-1]
            examples[typ]=dict(word=word,cols=cols,physical=out,matchings=independent)
    return dict(total=1<<len(swaps),switches=swaps,counts=counts,examples=examples)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("radius",type=int,nargs="?",default=2)
    p.add_argument("--full-table",action="store_true")
    args=p.parse_args()
    print(json.dumps(full_table() if args.full_table else check(args.radius)))
