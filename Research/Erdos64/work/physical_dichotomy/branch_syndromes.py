"""Exact one-defect tests with branch vertices as sources on one color."""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
PREV=ROOT.parent/"descent_stage2"
sys.path.insert(0,str(PREV))
from weighted_series import unpack_graph6


def basis(columns):
    pivots={}
    dependent=[]
    for i,col in enumerate(columns):
        mask=1<<i
        while col and col.bit_length() in pivots:
            v,w=pivots[col.bit_length()]
            col^=v;mask^=w
        if col:
            pivots[col.bit_length()]=(col,mask)
        else:
            dependent.append(mask)
    def solve(target):
        mask=0
        while target:
            if target.bit_length() not in pivots:
                return None
            v,w=pivots[target.bit_length()]
            target^=v;mask^=w
        return mask
    return solve,dependent


def row(T,colors,side):
    sites=[v for v in range(len(T)) if colors[v]==side and len(T[v])==3]
    mids=[v for v in range(len(T)) if colors[v]!=side]
    syscols=[sum(1<<w for w in T[v]) for v in sites]
    solve,ker=basis(syscols)
    raw_targets=[w for w in mids if solve(1<<w) is not None]
    # Separate middle sites according to whether they impose an equality,
    # a forced zero, a branch parity equation, or a vacuous equation.
    idx={v:i for i,v in enumerate(sites)}
    eq=[];pins=[];unit=[0]*len(sites)
    for w in mids:
        nb=sorted(idx[v] for v in T[w] if v in idx)
        if len(T[w])==3:
            for i in nb:unit[i]^=1<<w
        elif len(nb)==2:eq.append((w,*nb))
        elif len(nb)==1:pins.append((w,nb[0]))
    def partition(skip):
        parent=list(range(len(sites)))
        def find(i):
            while parent[i]!=i:
                parent[i]=parent[parent[i]]
                i=parent[i]
            return i
        for w,i,j in eq:
            if w!=skip:parent[find(i)]=find(j)
        parts={}
        for i in range(len(sites)):parts.setdefault(find(i),[]).append(i)
        return list(parts.values())
    def compress(skip):
        parts=partition(skip)
        pin={i for w,i in pins if w!=skip}
        C=[p for p in parts if not pin.intersection(p)]
        cols=[]
        for P in C:
            v=0
            for i in P:v^=unit[i]
            cols.append(v)
        return parts,C,cols
    parts,free,cols=compress(None)
    fs,dep=basis(cols)
    assert len(dep)==len(ker)
    targets={w for w in mids if len(T[w])==3 and fs(1<<w) is not None}
    for w,_,_ in eq:
        # Deleting an equality can introduce a new null vector only at a bridge.
        cp,free2,cols2=compress(w)
        if len(cp)>len(parts) and len(basis(cols2)[1])>len(dep):
            targets.add(w)
    for w,i in pins:
        _,free2,cols2=compress(w)
        if len(basis(cols2)[1])>len(dep):targets.add(w)
    assert targets==set(raw_targets)
    one_site=[]
    for m,nb in enumerate(T):
        if colors[m]!=side or len(nb)!=2:continue
        k=solve(sum(1<<w for w in nb))
        if k is not None:
            V=[v for i,v in enumerate(sites) if k>>i&1]+[m]
            assert all(len(T[w]&set(V))%2==0 for w in mids)
            one_site.append(dict(mark=m,vertices=V))
    return dict(branches=len(sites),components=len(parts),free=len(free),pins=len(pins),
                nullity=len(dep),syndrome_one=sorted(targets),
                single_source_defects=one_site,
                certified_witnesses=[dict(odd=w,vertices=[v for i,v in enumerate(sites) if mask>>i&1])
                    for w,mask in [(None,x) for x in ker]+[(w,solve(1<<w)) for w in sorted(targets)]])


def main():
    hard=json.loads((ROOT/"completion_results.json").read_text())[-1]["result"]
    old=json.loads((PREV/"crossing_kernel.json").read_text())
    old78=json.loads((PREV/"weighted_g78.json").read_text())
    adj=unpack_graph6(old78["source_graph6"])
    hosts=[("G40",hard["color"],hard["T"]+hard["M"]),("G44",old["color"],old["edges"]),
           ("G78",[int(v in old78["side"]) for v in range(len(adj))],
            [(i,j) for i,ns in enumerate(adj) for j in ns if i<j])]
    results={}
    for name,col,edges in hosts:
        T=[set() for _ in col]
        for x,y in edges:
            if col[x]!=col[y]:
                T[x].add(y);T[y].add(x)
        assert all(len(z) in (2,3) for z in T)
        cases=[row(T,col,c) for c in (0,1)]
        for rec in cases:
            for trial in rec["certified_witnesses"]:
                Z=set(trial["vertices"])
                odd=[v for v,adj in enumerate(T) if len(adj&Z)%2]
                assert Z and odd==([] if trial["odd"] is None else [trial["odd"]])
        results[name]=cases
        print(name,[(r["free"],r["nullity"],len(r["syndrome_one"]),len(r["single_source_defects"]))
                    for r in cases])
    (ROOT/"branch_syndromes.json").write_text(json.dumps(results,indent=1)+"\n")


if __name__=="__main__":
    main()
