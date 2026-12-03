"""Reconstruct the two projections from physical paths and compute their binary boundary data by quotient reduction."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor
from pathlib import Path
import argparse,json
from reciprocal_check import bits,expand,four_demands,inverse,two_mate_cycle

HERE=Path(__file__).resolve().parent


def quotient(cs,n):
    basis={}
    def normal(v):
        for j,h in sorted(basis.items(),reverse=True):
            if v>>j&1:v^=h
        return v
    for c in cs:
        h=normal(sum(1<<j for j in c))
        assert h
        basis[h.bit_length()-1]=h
    missing=sorted(set(range(n))-set(basis))
    assert len(missing)==3
    return [sum(((normal(1<<j)>>p)&1)<<i for i,p in enumerate(missing)) for j in range(n)]


def profile(inc):
    n=len(inc)
    rows=[[i for i,c in enumerate(inc) if j in c] for j in range(n)]
    port=[i for i,c in enumerate(inc) if len(c)==2]
    holes=[j for j,r in enumerate(rows) if len(r)==2]
    assert len(port)==len(holes)==3 and all(len(c) in (2,3) for c in inc+rows)
    assert all(len(set(a)&set(b))<=1 for a,b in combinations(inc,2))
    labs=quotient([c for c in inc if len(c)==3],n)
    residues=[reduce(xor,(labs[j] for j in inc[i])) for i in port]
    assert set(labs)==set(range(1,8)) and all(labs.count(labs[j])>=2 for j in holes)
    order=port+[i for i in range(n) if i not in port]
    _,slack=expand([inc[i] for i in order],labs)
    return dict(port_labels=[labs[j] for j in holes],residues=residues,expansion_slack=slack)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file',type=Path)
    args=p.parse_args()
    data=json.loads(args.file.read_text())
    cols=data['cols'];m=len(cols);rows=[[i for i,c in enumerate(cols) if j in c] for j in range(m)]
    result={}
    B=[set(m+j for j in c) for c in cols]+list(map(set,rows))
    for name,inc in [('ylabels',cols),('xlabels',rows)]:
        labs=data[name];inv=inverse(inc)
        assert labs==[sum(((inv[i]>>j)&1)<<i for i in range(3)) for j in range(m)]
        assert set(labs)==set(range(1,8)) and labs[:3]==[3,3,4] and labs.count(3)==2
        assert [tuple(sorted(labs[j] for j in c)) for c in inc[:2]]==[(4,5),(4,6)]
        for a,b in ((0,1),(1,0)):assert all(not(inv[i]>>a&1) for i,c in enumerate(inc) if b in c)
        assert all(len(set(c)&set(d))<=1 for c,d in combinations(inc,2))
        _,slack=expand(inc,labs)
        U=[i for i,x in enumerate(labs) if x in (1,2)]
        V=[i for i,x in enumerate(labs) if x in (4,7)]
        mid={}
        for i,u in enumerate(U):
            for j,v in enumerate(V):
                common=[k for k,c in enumerate(inc) if u in c and v in c]
                if common:
                    a,=common
                    assert a not in mid.values()
                    mid[i,j]=a
        H=[[j for j in range(len(V)) if (i,j) in mid] for i in range(len(U))]
        HT=[[i for i in range(len(U)) if (i,j) in mid] for j in range(len(V))]
        result[name]=dict(outer_expansion=slack,projected_classes=[len(U),len(V)],
                          forward=profile(H),reverse=profile(HT))
    demands=four_demands(B,m)
    assert demands
    result['cut_demand_paths']=demands
    witness=next(c for k in (4,8,16,32,64) if (c:=two_mate_cycle(B,m,k)))
    assert len(witness)==len(set(witness)) and len(witness)&(len(witness)-1)==0
    assert all(b in B[a] or {a,b} in [{0,1},{m,m+1}] for a,b in zip(witness,witness[1:]+witness[:1]))
    result['physical_two_mate_dyadic']=witness
    dest=args.file.with_name(args.file.stem+'_check.json')
    dest.write_text(json.dumps(result,indent=1)+'\n')
    print(result['xlabels'],result['ylabels'],'two-mate length',len(witness))


if __name__=='__main__':main()
