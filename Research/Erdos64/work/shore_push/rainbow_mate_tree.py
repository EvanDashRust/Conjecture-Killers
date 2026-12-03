"""Extract an ordinary spanning tree by cofactors and test both real mate chords."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import json

from mutual_realize import rank


HERE=Path(__file__).resolve().parent
ACTIVE={1,2,5,6}


def path(tree,s,t):
    pred={s:None}
    todo=[s]
    for v in todo:
        if v==t:
            break
        for w in tree[v]:
            if w not in pred:
                pred[w]=v
                todo.append(w)
    out=[t]
    while out[-1]!=s:
        out.append(pred[out[-1]])
    return out[::-1]


def xor_cycle(p,q,left,right):
    toggled=set()
    for chain in (p,q,left,right):
        for a,b in zip(chain,chain[1:]):
            h=tuple(sorted((a,b)))
            if h in toggled:
                toggled.remove(h)
            else:
                toggled.add(h)
    adj={}
    for a,b in toggled:
        adj.setdefault(a,[]).append(b)
        adj.setdefault(b,[]).append(a)
    if any(len(N)!=2 for N in adj.values()):
        return []
    cycle=[left[1]]
    prev=None
    while True:
        u=cycle[-1]
        w=next(v for v in adj[u] if v!=prev)
        if w==cycle[0]:
            return cycle if len(cycle)==len(adj) else []
        cycle.append(w)
        prev=u


def check(data,reverse=False):
    cols=data["cols"]
    m=len(cols)
    xl,yl=data["xlabels"],data["ylabels"]
    if reverse:
        cols=[[x for x,c in enumerate(cols) if y in c] for y in range(m)]
        xl,yl=yl,xl
    rows=[[x for x,c in enumerate(cols) if y in c] for y in range(m)]
    act=[x for x in range(3,m) if xl[x] in ACTIVE]
    passive=sorted(set(range(3,m))-set(act))
    ends={y:[x for x in rows[y] if x in act] for y in range(3,m)}
    assert all(len(e)==2 for e in ends.values())
    sockets=set(cols[0]+cols[1]+cols[2])
    tips=[next(x for x in rows[i] if x in act) for i in (0,1)]
    left=[tips[0],m,m+1,tips[1]]
    counter=Counter()
    good={}
    root=act[0]
    for special in range(3,m):
        if yl[special] not in ACTIVE or special in sockets:
            continue
        vectors=[sum(1<<y for y in cols[x] if y>=3 and y!=special) for x in act if x!=root]
        options=[[v for v in cols[x] if v>=3 and v!=special] for x in passive]
        choices=[sum(1<<v for v in c) for c in options]
        assert rank(vectors+choices)==m-4
        removed=[special]
        for i,c in enumerate(options):
            for v in sorted(c):
                choices[i]=1<<v
                if rank(vectors+choices)==m-4:
                    removed.append(v)
                    break
            else:
                raise AssertionError("multilinearity at the passive column")
        assert len(removed)==len(set(removed)) and not sockets.intersection(removed)
        tree={u:[] for u in act}
        for v,e in ends.items():
            if v in removed:
                continue
            tree[v+m]=e.copy()
            for x in e:
                tree[x].append(v+m)
        p=path(tree,*tips)
        for v,w in product(cols[0],cols[1]):
            right=[m+v,0,1,m+w]
            q=path(tree,m+v,m+w)
            cy=xor_cycle(p,q,left,right)
            if cy:
                assert len(cy)==len(set(cy))
                for a,b in zip(cy,cy[1:]+cy[:1]):
                    if a>b:
                        a,b=b,a
                    assert (a,b) in ((0,1),(m,m+1)) or a<m<=b and b-m in cols[a]
                if len(cy)&(len(cy)-1)==0:
                    physical=[(u+m)%(2*m) if reverse else u for u in cy]
                    good.setdefault(len(cy),dict(omitted=special,cotree=removed,
                                                   right_sockets=[v,w],cycle=physical))
            counter[len(cy)]+=1
    return dict(reverse=reverse,root=root,lengths=dict(sorted(counter.items())),dyadics=good)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("sources",nargs="+")
    args=ap.parse_args()
    for token in args.sources:
        data=json.loads((HERE/token).read_text())
        print(json.dumps(dict(source=token,orientations=[check(data,r) for r in (False,True)])),flush=True)
