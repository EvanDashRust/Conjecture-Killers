"""Permute only α-to-B incidences, preserving ring membership and all label triples."""
from collections import defaultdict
import argparse
import json
from pathlib import Path
import random

from marked_factor_routes import GROUP, explore
from mutual_realize import rank

HERE = Path(__file__).resolve().parent


def setup(data, contact_types=("b","b")):
    cols, xl, yl = data["cols"], data["xlabels"], data["ylabels"]
    m = len(cols)
    rows = [{x for x,c in enumerate(cols) if y in c} for y in range(m)]
    active = {x for x in range(3,m) if GROUP[xl[x]] in ("a","c")}
    alpha = [y for y in range(m) if GROUP[yl[y]] == "a"]
    choices = [next(y for y in cols[i] if GROUP[yl[y]] == contact_types[i]) for i in (0,1)]
    adj = {x:[] for x in range(2*m)}
    def link(u,v):
        adj[u].append(v)
        adj[v].append(u)
    for y in range(2,m):
        if y not in alpha:
            for x in rows[y] & active:
                link(x,m+y)
    owner = {}
    for x in sorted(active):
        if x in owner:
            continue
        ring = [x]
        owner[x] = x
        for u in ring:
            for v in adj[u]:
                if v not in owner:
                    ring.append(v)
                    owner[v] = x
    link(0,1)
    for i,y in enumerate(choices):
        link(i,m+y)
    for y in (0,1):
        for x in rows[y] & active:
            link(x,m+y)
    def has_dyadic(extra=None):
        if extra is not None:
            u,y,v = extra
            link(u,m+y)
            link(v,m+y)
        def dfs(u,used,depth):
            if u == m+1:
                return used & 1 and not depth & (depth-1)
            return any(dfs(v,used | (1<<v),depth+1) for v in adj[u] if not (used>>v & 1))
        res = bool(dfs(m,1<<m,1))
        if extra is not None:
            adj[u].remove(m+y)
            adj[v].remove(m+y)
            adj[m+y].clear()
        return res
    if has_dyadic():
        return None
    old, blocks, options = {}, defaultdict(list), {}
    for y in alpha:
        b, = [x for x in rows[y] if GROUP[xl[x]]=="c"]
        old[y] = b
        blocks[(yl[y],xl[b],owner[b])].append(y)
    for group in blocks.values():
        for y in group:
            a, = [x for x in rows[y] if GROUP[xl[x]]=="a"]
            fixed = rows[y]-{old[y]}
            options[y] = []
            for other in group:
                b = old[other]
                if any(len((fixed|{b}) & rows[z])>1 for z in range(m) if z not in alpha):
                    continue
                if not has_dyadic((a,y,b)):
                    options[y].append(b)
    return rows, old, options


def perfect(options,rng):
    order=list(options)
    rng.shuffle(order)
    adjacent={y:options[y].copy() for y in order}
    for vs in adjacent.values():
        rng.shuffle(vs)
    owner={}
    def augment(y,seen):
        for v in adjacent[y]:
            if v in seen:
                continue
            seen.add(v)
            if v not in owner or augment(owner[v],seen):
                owner[v]=y
                return True
        return False
    for y in order:
        if not augment(y,set()):
            return None
    return {y:v for v,y in owner.items()}


def search(data,tries,seed,all_contacts=False):
    spec=setup(data)
    if spec is None:
        return {"reason":"fixed dyadic with zero excursions"}
    rows,old,options=spec
    if all_contacts:
        for types in (("b","c"),("c","b"),("c","c")):
            other=setup(data,types)
            if other is None:
                return {"reason":"fixed dyadic with zero excursions","type":types}
            for y,vs in options.items():
                options[y]=sorted(set(vs).intersection(other[2][y]))
    rng=random.Random(seed)
    m=len(rows)
    for it in range(tries):
        assignment=perfect(options,rng)
        if assignment is None:
            return {"reason":"no feasible matching", "options":options}
        changed=[(r-{old[y]})|{assignment[y]} if y in old else r.copy()
                 for y,r in enumerate(rows)]
        if rank([sum(1<<x for x in r) for r in changed])!=m:
            continue
        cols=[[y for y,r in enumerate(changed) if x in r] for x in range(m)]
        new={k:data[k] for k in ("xlabels","ylabels")}
        new["cols"]=cols
        assert all(len(u&v)<=1 for i,u in enumerate(changed) for v in changed[i+1:])
        result=explore(new,False,1)[0]
        case=next(c for c in result["cases"] if c["labels"]==[4,4])
        assert not case["witnesses"]
        if all_contacts:
            assert not any(c["witnesses"] for c in result["cases"])
        return {"attempt":it,"matching":assignment,"fixed_contacts":case,"donor":new}
    return {"reason":"invertibility not obtained within attempt bound", "options":options}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("--tries",type=int,default=128)
    p.add_argument("--seed",type=int,default=640021)
    p.add_argument("--all-contacts",action="store_true")
    args=p.parse_args()
    data=json.loads((HERE/args.source).read_text())
    print(json.dumps(dict(source=args.source,seed=args.seed,tries=args.tries,
                          all_contacts=args.all_contacts,
                          result=search(data,args.tries,args.seed,args.all_contacts))))
