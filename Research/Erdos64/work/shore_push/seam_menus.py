"""Compute exact simple terminal menus and check one-cap simulations for every seam pair."""
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
PAIRS=list(combinations(range(3),2))


def menus(edges,ports):
    adj={}
    for a,b in edges:
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    def lengths(a,b):
        found=set()
        def walk(v,used,k):
            if v==b:
                found.add(k)
                return
            for w in adj[v]:
                if not used>>w & 1:
                    walk(w,used|(1<<w),k+1)
        walk(a,1<<a,0)
        return frozenset(found)
    return tuple(lengths(ports[i],ports[j]) for i,j in PAIRS)


def records():
    d=json.loads((HERE/'seam_residue_test.json').read_text())
    out={}
    for key,cap in d['examples'].items():
        sites=[y for x,y in cap['removed']]
        ms=[]
        for k,r in enumerate(cap['decoders']):
            ports=sites[:]
            ports[k]=r['long_tail'][0]
            ms.append(menus([(a,b) for a,b,c in r['normal_routes']],ports))
        out[key]=ms
    return out


def catalogue():
    sys.path.insert(0,str(HERE.parent/'terminal_spectra'))
    from threepole_caps import TOKENS,graph
    out={}
    for name,t in TOKENS.items():
        edges,adj,ports=graph(t)
        for perm in permutations(ports):
            spectrum=menus(edges,perm)
            out.setdefault(spectrum,(name,perm))
    return out


def physical_menu(ms):
    return [set.union(*[{v+int(k in p) for v in ms[k][j]} for k in range(3)]) for j,p in enumerate(PAIRS)]


def simulations(ms,options,order_limit=None):
    real=physical_menu(ms)
    for spec,name in options.items():
        if order_limit is not None and {'triangle':3,'seven_a':7,'seven_b':7,'fifteen':15}[name[0]]>order_limit:
            continue
        for k in range(3):
            # At most one new degree-two vertex for the wedge. A zero-length join identifies terminals.
            for w in product(range(3),repeat=3):
                if sum(x==2 for x in w)>1:
                    continue
                # Two fusions permit duplicate edges if the two chosen terminals in both caps
                # happen to be adjacent. Keep at most one fusion in this graph-independent test.
                if w.count(0)>1:
                    continue
                shifts=[w[i]+w[j]-1-int(k in (i,j)) for i,j in PAIRS]
                if all({v+d for v in s}<=u for s,d,u in zip(spec,shifts,real)):
                    return dict(emulator=name,right_long=k,weights=w)
    return None


def main():
    cats=catalogue()
    base=list(cats)
    out={}
    census={}
    for ids in product(range(len(base)), repeat=3):
        bound=max({'triangle':3,'seven_a':7,'seven_b':7,'fifteen':15}[cats[base[i]][0]] for i in ids)
        sol=simulations([base[i] for i in ids],cats,bound)
        if not sol:
            key=tuple(cats[base[i]][0] for i in ids)
            census[key]=census.get(key,0)+1
    out['abstract_catalogue']={'distinct_spectra':len(base),'assignments':len(base)**3,
                  'unresolved':sum(census.values()),'unresolved_types':{str(k):v for k,v in census.items()}}
    for k,ms in records().items():
        compare=[]
        for j,p in enumerate(PAIRS):
            outside=next(a for a in range(3) if a not in p)
            compare.append(dict(pair=p,outside_in_union=(ms[outside][j]<=ms[p[0]][j]|ms[p[1]][j]),
                               inside_in_outside=[i for i in p if ms[i][j]<=ms[outside][j]]))
        out[k]=dict(menus=[[sorted(s) for s in x] for x in ms],comparisons=compare,
                    catalogue_simulation=simulations(ms,cats))
    (HERE/'seam_menus.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['abstract_catalogue'])
    for k in records():
        print(k,out[k]['comparisons'],out[k]['catalogue_simulation'])


if __name__=='__main__':
    main()
